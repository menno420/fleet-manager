#!/usr/bin/env python3
"""Move files inside a repository and rewrite every mention of them.

Moving a file by hand breaks the links that point at it, and a stub left behind
is one more file in the folder being tidied. This tool reads every tracked text
file, rewrites each mention of a moved file, rewrites the moved files' own
relative links, checks the result, and only then writes anything.

    python3 tools/archive_move.py docs/old-plan.md --to docs/archive          # look
    python3 tools/archive_move.py docs/old-plan.md --to docs/archive --apply  # do it
    python3 tools/archive_move.py --list names.txt --to docs/archive/planning \\
        --repo ../superbot --refuse-if-mentioned-in disbot --also .

What it rewrites
  * Markdown links and reference definitions, relative to the file they are in;
    a dead link that plainly meant a moved file is repaired
  * paths in prose, code and data: ``docs/a.md``, ``planning/a.md``, ``../a.md``
  * links to this repository's own main branch on GitHub

What it leaves, and says so
  * a link or path pinned to a commit: the file is still there, at that commit
  * a bare file name with no folder: it is still that file's name
  * the same path in another repository
  * files matching ``--leave GLOB``, for records that must keep what they said

What it cannot decide, and lists under "read by hand"
  * code that lists or globs the folder a file leaves
  * in the ``--also`` checkout, a path with no repository's name before it

It refuses, writing nothing, when a source is not tracked, a destination exists,
a file named by ``--refuse-if-mentioned-in`` mentions a source, or a link that
works now would stop working.

Exit codes: 0 done (or a clean dry run) · 1 refused · 2 wrong usage.
"""
from __future__ import annotations

import argparse
import fnmatch
import os
import posixpath
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

# [text](target "title") · ![alt](target) · [text](<target with spaces>)
LINK = re.compile(r"\]\(\s*(?:<(?P<angle>[^<>\n]*)>|(?P<plain>[^\s()<>]+(?:\([^\s()]*\)[^\s()<>]*)*))")
# [label]: target
REFDEF = re.compile(r"^ {0,3}\[[^\]\n]+\]:[ \t]+<?(?P<plain>[^\s<>]+)>?", re.M)
HREF = re.compile(r"(?:href|src)=[\"'](?P<plain>[^\"'\n]+)[\"']")
PINNED = re.compile(  # `path` @ `abc1234`, or a link's text whose address is a commit
    r"[`\"']?\s*@\s*`?[0-9a-f]{7,40}\b|[`\"']?\]\(https?://[^\s)]*/[0-9a-f]{40}/")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
PATH_CHARS = r"A-Za-z0-9_@%+~./\-"
CODE_SUFFIXES = {".py", ".sh", ".js", ".cjs", ".mjs", ".ts", ".yml", ".yaml", ".toml", ".json", ".cfg"}
MOVING_BRANCHES = ("main", "master", "HEAD")


class Refused(Exception):
    """The move would break something, or was asked for wrongly."""


@dataclass
class Plan:
    moves: dict[str, str]
    edits: dict[str, str] = field(default_factory=dict)  # path (old name) -> new text
    rewritten: Counter = field(default_factory=Counter)  # path -> mentions rewritten
    left: dict[str, Counter] = field(default_factory=dict)  # reason -> path counts
    by_hand: list[str] = field(default_factory=list)

    def leave(self, reason: str, path: str) -> None:
        self.left.setdefault(reason, Counter())[path] += 1


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if done.returncode != 0:
        raise Refused(f"git {' '.join(args[:2])}: {done.stderr.strip()}")
    return done.stdout


def tracked(repo: Path) -> list[str]:
    return [p for p in git(repo, "ls-files", "-z").split("\0") if p]


def read_text(path: Path) -> str | None:
    """The file's text exactly as stored, or None when it is not text."""
    if path.is_symlink() or not path.is_file():
        return None
    try:
        return path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        return None


def origin_name(repo: Path) -> str | None:
    """``owner/name`` from the origin remote, when there is one."""
    done = subprocess.run(["git", "-C", str(repo), "remote", "get-url", "origin"],
                          capture_output=True, text=True)
    m = re.search(r"([\w.-]+)/([\w.-]+?)(?:\.git)?/?$", done.stdout.strip())
    return f"{m.group(1)}/{m.group(2)}" if done.returncode == 0 and m else None


def split_target(target: str) -> tuple[str, str]:
    """Separate a link's path from its ``#anchor`` or ``?query``."""
    cut = min((i for i in (target.find("#"), target.find("?")) if i >= 0), default=len(target))
    return target[:cut], target[cut:]


def relative(target: str, start: str, like: str) -> str:
    out = posixpath.relpath(target, start or ".")
    if like.startswith("./") and not out.startswith("."):
        out = "./" + out
    return out + ("/" if like.endswith("/") and not out.endswith("/") else "")


class Rewriter:
    """Rewrites one file's text for a set of moves."""

    def __init__(self, plan: Plan, paths: set[str], name: str | None, foreign: bool = False):
        self.plan, self.name, self.foreign = plan, name, foreign
        self.paths = paths
        self.dirs = {str(d) for p in paths for d in Path(p).parents}
        self.by_base: dict[str, list[str]] = {}
        for old in plan.moves:
            self.by_base.setdefault(posixpath.basename(old), []).append(old)
        bases = "|".join(re.escape(b) for b in sorted(self.by_base, key=len, reverse=True))
        self.token = re.compile(
            rf"(?P<url>https?://[{PATH_CHARS}:]*?/)?(?P<path>[{PATH_CHARS}]*(?<![A-Za-z0-9_@%+~.\-])(?:{bases}))"
            r"(?![A-Za-z0-9_])")

    def meant(self, path: str) -> str | None:
        """The moved file a dead link was meant for, when only one fits."""
        tail = re.sub(r"^(?:\.{1,2}/)+", "", path)
        if "/" not in tail:
            return None
        fits = [old for old in self.plan.moves if old == tail or old.endswith("/" + tail)]
        return fits[0] if len(fits) == 1 else None

    # -- links inside a file, resolved the way a reader's click resolves them

    def link_spans(self, text: str, here: str, there: str) -> list[tuple[int, int, str]]:
        spans = []
        for pattern in (LINK, REFDEF, HREF):
            for m in pattern.finditer(text):
                group = "angle" if m.groupdict().get("angle") is not None else "plain"
                target, (start, end) = m.group(group), m.span(group)
                if not target or SCHEME.match(target) or target.startswith(("#", "/", "//")):
                    continue
                path, rest = split_target(target)
                if not path:
                    continue
                aim = posixpath.normpath(posixpath.join(posixpath.dirname(here), path))
                if aim in self.plan.moves:
                    new = self.plan.moves[aim]
                elif aim in self.paths or aim in self.dirs:
                    if here == there:
                        continue
                    new = aim
                elif (old := self.meant(path)) is not None:
                    new = self.plan.moves[old]  # already dead: repair it on the way
                else:
                    continue
                spans.append((start, end, relative(new, posixpath.dirname(there), path) + rest))
        return spans

    # -- every other mention: prose, code, data, full GitHub links

    def mention(self, m: re.Match, text: str, here: str, there: str) -> str | None:
        """The replacement for one mention, or None to leave it."""
        whole, path = m.group(0), m.group("path")
        olds = self.by_base[next(b for b in sorted(self.by_base, key=len, reverse=True) if path.endswith(b))]
        if m.group("url"):
            for old in olds:
                if not whole.endswith("/" + old):
                    continue
                head = whole[: -len(old)]
                on_main = any(head.endswith(f"/{b}/") for b in MOVING_BRANCHES)
                if self.name is None or f"/{self.name}/" not in head:
                    self.plan.leave("another repository's file of the same path", here)
                elif not on_main:
                    self.plan.leave("pinned to a commit or branch", here)
                else:
                    return head + self.plan.moves[old]
            return None
        if "/" not in path:
            if not self.foreign:
                self.plan.leave("a bare file name", here)
            return None
        if re.search(r"\b[0-9a-f]{7,40}:$", text[max(0, m.start() - 41): m.start()]) or PINNED.match(text, m.end()):
            self.plan.leave("pinned to a commit or branch", here)
            return None
        for old in olds:
            new = self.plan.moves[old]
            for prefix in filter(None, (self.name, (self.name or "/").split("/")[1])):
                if path == f"{prefix}/{old}":
                    return f"{prefix}/{new}"
        if self.foreign:
            if path not in olds or path in self.paths:
                return None
            # This checkout has no such file, but several repositories may.
            short = re.escape((self.name or "/").split("/")[1])
            if re.search(rf"(?<![\w-]){short}(?![\w-])[^\w\n]*\n?[^\w\n]*$", text[max(0, m.start() - 60): m.start()]):
                return self.plan.moves[path]
            self.plan.by_hand.append(f"{here}: `{path}` names no repository; left as it is")
            return None
        base = posixpath.dirname(here)
        aim = posixpath.normpath(posixpath.join(base, path))
        for old in olds:
            new = self.plan.moves[old]
            if path in (old, "./" + old, "/" + old):
                return path[: len(path) - len(old)] + new
            if aim == old:
                return relative(new, posixpath.dirname(there), path)
            if old.endswith("/" + path):
                stem = old[: -len(path)]
                return new[len(stem):] if new.startswith(stem) else new
        if posixpath.basename(path) in self.by_base:
            self.plan.leave("another file of the same name", here)
        return None

    def rewrite(self, text: str, here: str, there: str) -> str:
        spans = [] if self.foreign else self.link_spans(text, here, there)
        taken = sorted((s, e) for s, e, _ in spans)

        def free(start: int, end: int) -> bool:
            return all(end <= s or start >= e for s, e in taken)

        for m in self.token.finditer(text):
            if free(*m.span()):
                new = self.mention(m, text, here, there)
                if new is not None and new != m.group(0):
                    spans.append((*m.span(), new))
        spans = [s for s in spans if text[s[0]:s[1]] != s[2]]
        for start, end, new in sorted(spans, reverse=True):
            text = text[:start] + new + text[end:]
        if spans:
            self.plan.rewritten[here] += len(spans)
        return text


def dead_links(texts: dict[str, str], paths: set[str]) -> set[tuple[str, str]]:
    """Every (file, target) whose relative Markdown link reaches nothing."""
    dirs = {str(d) for p in paths for d in Path(p).parents}
    dead = set()
    for path, text in texts.items():
        if not path.endswith(".md"):
            continue
        for pattern in (LINK, REFDEF):
            for m in pattern.finditer(text):
                target = m.groupdict().get("angle") or m.group("plain")
                if not target or SCHEME.match(target) or target.startswith(("#", "/")):
                    continue
                aim = posixpath.normpath(posixpath.join(posixpath.dirname(path), split_target(target)[0]))
                if aim not in paths and aim not in dirs:
                    dead.add((path, aim))
    return dead


def make_plan(repo: Path, sources: list[str], dest: str, *, guard: tuple[str, ...] = (),
              leave: tuple[str, ...] = (), name: str | None = None) -> Plan:
    paths = set(tracked(repo))
    moves: dict[str, str] = {}
    for src in sources:
        src = posixpath.normpath(src)
        new = posixpath.join(posixpath.normpath(dest), posixpath.basename(src))
        if src not in paths:
            raise Refused(f"{src} is not a tracked file in {repo}")
        if new in paths or new in moves.values() or (repo / new).exists():
            raise Refused(f"{new} already exists")
        moves[src] = new
    if not moves:
        raise Refused("nothing to move")
    plan = Plan(moves)
    name = name or origin_name(repo)
    texts = {p: t for p in sorted(paths) if (t := read_text(repo / p)) is not None}

    for folder in guard:
        folder = folder.rstrip("/") + "/"
        hits = {old for p, t in texts.items() if p.startswith(folder)
                for old in moves if posixpath.basename(old).removesuffix(".md") in t}
        if hits:
            raise Refused(f"{folder} mentions: " + ", ".join(sorted(hits)))

    writer = Rewriter(plan, paths, name)
    after: dict[str, str] = {}
    for path, text in texts.items():
        there = moves.get(path, path)
        if path not in moves and any(fnmatch.fnmatch(path, g) for g in leave):
            if writer.token.search(text):
                plan.leave("left on request", path)
            after[there] = text
            continue
        new = writer.rewrite(text, path, there)
        after[there] = new
        if new != text:
            plan.edits[path] = new

    # A link that was dead before stays reported by whoever checks links. Only
    # a link this move would kill is this tool's business.
    old_name = {v: k for k, v in moves.items()}
    before = {(moves.get(p, p), moves.get(a, a)) for p, a in dead_links(texts, paths)}
    new_paths = {moves.get(p, p) for p in paths}
    killed = {(p, a) for p, a in dead_links(after, new_paths) if (p, a) not in before
              and not (p in old_name and any(q == p for q, _ in before))}
    # A moved file's already-dead links resolve to a new dead address, so they
    # are compared by count rather than by address.
    for p in old_name:
        was = sum(1 for q, _ in before if q == p)
        now = sum(1 for q, _ in dead_links({p: after[p]}, new_paths)) if p in after else 0
        if now > was:
            killed.add((p, f"{now - was} of its own links"))
    if killed:
        raise Refused("these links would stop working:\n" + "\n".join(f"  {p} -> {a}" for p, a in sorted(killed)))

    folders = {posixpath.dirname(p) for p in moves} - {""}
    for path, text in texts.items():
        if Path(path).suffix not in CODE_SUFFIXES or path in moves:
            continue
        for folder in sorted(folders):
            leaf = posixpath.basename(folder)
            if re.search(rf"{re.escape(folder)}/?(?:\*|[\"'`]|$)|[\"']{re.escape(leaf)}[\"']", text, re.M):
                plan.by_hand.append(f"{path}: names the folder {folder}")
                break
    return plan


def plan_other(repo: Path, plan: Plan, name: str) -> Plan:
    """The mentions of the moved files in another repository's checkout."""
    other = Plan(plan.moves)
    paths = tracked(repo)
    writer = Rewriter(other, set(paths), name, foreign=True)
    for path in paths:
        text = read_text(repo / path)
        if text is not None and (new := writer.rewrite(text, path, path)) != text:
            other.edits[path] = new
    return other


def apply(repo: Path, plan: Plan, *, move: bool = True) -> None:
    for path, text in plan.edits.items():
        (repo / path).write_bytes(text.encode("utf-8"))
    if not move:
        return
    for old, new in plan.moves.items():
        (repo / new).parent.mkdir(parents=True, exist_ok=True)
        git(repo, "mv", old, new)


def report(repo: Path, plan: Plan, *, moved: bool = True) -> None:
    if moved:
        print(f"{repo}: {len(plan.moves)} file(s) to move")
        for old, new in plan.moves.items():
            print(f"  {old} -> {new}")
    print(f"{repo}: {sum(plan.rewritten.values())} mention(s) rewritten in {len(plan.edits)} file(s)")
    for path, count in sorted(plan.rewritten.items()):
        print(f"  {count:3}  {path}")
    for reason, where in sorted(plan.left.items()):
        print(f"left, {reason}: {sum(where.values())} in {len(where)} file(s)")
    if plan.by_hand:
        print("read by hand:")
        for line in sorted(set(plan.by_hand)):
            print(f"  {line}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*", help="files to move, as paths from the repository root")
    ap.add_argument("--list", type=Path, help="a text file naming one file to move per line")
    ap.add_argument("--to", required=True, help="the folder they move to, from the repository root")
    ap.add_argument("--repo", type=Path, default=Path("."), help="the repository to move them in")
    ap.add_argument("--also", type=Path, action="append", default=[],
                    help="another repository's checkout whose mentions of the moved files are rewritten too")
    ap.add_argument("--refuse-if-mentioned-in", action="append", default=[], metavar="FOLDER",
                    help="refuse when a file under FOLDER mentions a source")
    ap.add_argument("--leave", action="append", default=[], metavar="GLOB",
                    help="do not rewrite inside files matching GLOB")
    ap.add_argument("--apply", action="store_true", help="write the changes; without it nothing is written")
    args = ap.parse_args(argv)
    sources = list(args.files)
    if args.list:
        sources += [ln.strip() for ln in args.list.read_text().splitlines() if ln.strip()]
    if not sources:
        ap.error("name at least one file, or give --list")
    repo = args.repo.resolve()
    try:
        name = origin_name(repo)
        plan = make_plan(repo, sources, args.to, guard=tuple(args.refuse_if_mentioned_in),
                         leave=tuple(args.leave), name=name)
        others = []
        for path in args.also:
            if name is None:
                raise Refused("--also needs an origin remote to know this repository's name")
            others.append((path.resolve(), plan_other(path.resolve(), plan, name)))
        report(repo, plan)
        for path, other in others:
            report(path, other, moved=False)
        if args.apply:
            apply(repo, plan)
            for path, other in others:
                apply(path, other, move=False)
            print("written; review with `git diff --cached -M` and `git diff`, then commit")
        else:
            print("dry run: nothing written, add --apply to write")
    except Refused as why:
        print(f"refused, nothing written: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
