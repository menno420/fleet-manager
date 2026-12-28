#!/usr/bin/env python3
"""SessionStart — deliver the cold-orientation contract at the one moment it applies.

README.md owns task routing (D-0044, OD-27). Keep the six-step estate
inventory for moved-file diagnostics without assigning it to product tasks.

WHAT IT ADDS THAT PROSE CANNOT
------------------------------
Not the list — a session can already read the list. Three things prose cannot
carry, because each is only knowable at boot:

1. **That the apparatus loaded, and how much of it.** The boot triad's two
   dangerous cases — root is a satellite repo, root is the bare clone parent
   `/home/user` — are both SILENT: settings, hooks, skills and the auto-loaded
   CLAUDE.md go quiet with no error, and the session cannot tell "the rule did
   not apply" from "the rule never arrived". Two halves:
     · **Nothing loaded** — this hook did not run either, so its FIRING is the
       only signal, which is why the injected text names itself.
     · **This repo's `.claude/` did not auto-load, but its hooks are
       registered** — the state after `tools/install_root_hooks.py --apply`.
       That IS detectable, by comparing `CLAUDE_PROJECT_DIR` against this
       file's own location, and `_root_note` reports it. It reports only that
       much: the root could be a satellite repo with a full `.claude/` of its
       own, or the bare clone parent with none, and the comparison cannot tell
       them apart. From the inside both look exactly like a normal boot.
2. **Whether the estate documents are still there.** Same discipline as
   `tools/check_doc_routes.py`: a pointer at a moved or deleted doc is worse
   than no pointer, because the session stops looking. Every path is checked
   with `isfile` — matching that checker's `Path.is_file()`, so a directory
   reusing a document's old pathname still reports as missing — and a missing
   one is named rather than printed as a live link.
3. **Which start this is.** `source` distinguishes a cold boot from a resume or
   a post-compaction continuation. A warm start rechecks ownership and holds.

CONTRACT (identical to every other advisory hook here)
------------------------------------------------------
· Never blocks. Exit 0 on every path, including a crash — with ONE deliberate
  exception: `KeyboardInterrupt` and `SystemExit` are re-raised, so a SIGINT
  still terminates. Fail-open is a promise about bugs, not a licence to outlive
  the process that owns us (`owner_review.py`, MEASURED 2026-08-08). Flagged as
  a contract violation by the Gemini pass on the R2 fixes and kept — but the
  bullet used to read as an absolute, which is why it now names its exception.
· Writes nothing to the repo — telemetry goes to /tmp, so a session trying to
  keep a clean tree never finds this in `git status`.
· Every firing is countable at /tmp/claude-session-start/log.jsonl, INCLUDING
  the skips. That is not decoration: `owner_review.py` shipped a silent-skip
  path, its absence went unnoticed for eighteen days, and this estate rates a
  false guardrail as costlier than a false wall. A mechanism whose absence is
  invisible is indistinguishable from a working one.

Unlike `route_docs.py`, this one is NOT silent-by-default and NOT deduplicated.
Those rules exist because an advisory that fires on every tool call becomes
noise the session learns to skip. `SessionStart` fires once per SESSION-START
TRANSITION — not once per session, since `compact` and `clear` fire it again in
a live session (fm #992 R3; the earlier "once per session by construction" hid
exactly the repeated-compaction population this file's own source table
handles). A long session that compacts repeatedly therefore sees this repeatedly,
and the justification has to survive that rather than assume it away (fm #993
R4): it is bounded by transitions rather than tool calls, which is orders of
magnitude rarer than the per-call channel those rules were written for, and
`compact` is precisely the moment re-injection is worth most — and the estate's own measured
finding on selective firing (`docs/findings/2026-08-06-provenance-mechanism-measured.md`
§ 8: *"fixed-and-always-on and blended-into-conversation both avoid the
test-signal; selective firing is the worst of the three"*) argues against making
it conditional on content.

VERIFY
------
    # cold/warm routing — `made-up` MUST come back cold, not warm
    for s in made-up startup clear resume compact fork; do
      echo "{\"session_id\":\"t\",\"source\":\"$s\"}" > /tmp/in.json
      python3 .claude/hooks/session_start.py < /tmp/in.json | head -c 20; echo " <- $s"
    done
    echo '{"session_id":"t"}' | python3 .claude/hooks/session_start.py   # absent -> cold
    # rescue path: root is NOT the repo — reads must still resolve, and say so
    echo '{"source":"startup"}' > /tmp/in.json
    CLAUDE_PROJECT_DIR=/home/user python3 .claude/hooks/session_start.py < /tmp/in.json \
      | grep -c "MISSING AT THIS HEAD"      # must be 0
    echo 'not json' | python3 .claude/hooks/session_start.py             # exit 0, silent
    cat /tmp/claude-session-start/log.jsonl
"""

from __future__ import annotations

import json
import os
import sys
import time

CACHE_DIR = "/tmp/claude-session-start"
LOG = os.path.join(CACHE_DIR, "log.jsonl")

# The documents live beside THIS FILE, so resolve them from __file__ and never
# from the session root. `<repo>/.claude/hooks/session_start.py` → up three.
#
# The first version read CLAUDE_PROJECT_DIR first, and Codex caught what that
# breaks (fm #992, P2): the two are the same directory in an ordinary boot and
# DIFFERENT in exactly the case this hook is installed for by
# `tools/install_root_hooks.py`. There the root may be the bare clone parent
# `/home/user` OR a satellite repo, with the reads under
# `/home/user/fleet-manager` either way (the "there, root is the bare clone
# parent" phrasing here was the same over-claim `_root_note` carried — third
# surface, fm #993 R4) — so the
# env-first version would have reported all eight paths missing precisely on the
# rescue surface, or matched unrelated same-named files in another clone. A
# missing-doc warning that fires only when it is wrong is worse than none.
#
# Never `git rev-parse` here: a hook must not need a subprocess to find its own
# repo, and the rescue case has no repo at the session root to ask.
#
# `realpath`, not `abspath`: abspath does not resolve symlinks, and `_root_note`
# compares REPO against the session root with realpath on both sides. Mixing the
# two would make a symlinked checkout report a spurious "root is not this repo"
# warning — a false alarm in the one message whose whole value is that it only
# appears when something is genuinely wrong. Raised by the free-key Gemini pass
# on this fix commit (D-0019 cadence).
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))

# Set when Claude Code launched us. Compared against REPO rather than used as
# it: a mismatch calls for checking what loaded, which is worth
# saying out loud — but NOT which root replaced it. See _root_note.
SESSION_ROOT = os.environ.get("CLAUDE_PROJECT_DIR")

# README step 4 includes the roadmap and the deferred redirect. Keep those
# companion paths in diagnostics without presenting them as active directives.
READS = [
    "README.md",
    "docs/intent.md",
    "docs/current-state.md",
    "docs/planning/2026-07-26-consolidation-program.md",
    "docs/fleet-account-2026-07-26.md",
    "docs/owner-reflection-2026-07-21.md",
]
COMPANIONS = [
    "docs/planning/2026-08-08-agent-operating-environment-roadmap.md",
    "docs/planning/2026-08-30-fresh-start-redirect.md",
]

# WARM is the closed set; everything else is cold. A resume or a
# post-compaction continuation already walked the contract, or had its context
# dropped and re-reading is cheaper than re-injecting; `fork` inherits the
# parent's context.
#
# Stated as the WARM set rather than the cold one because the first version had
# it the other way round and got the default backwards — Codex, fm #992 (P2).
# `cold = source in {"startup","clear"} or source == "unknown"` sends a
# genuinely unrecognised value (an upstream sixth `source`, a typo) down the
# WARM path, which is the opposite of what this file's own docstring, the hooks
# README table and the commit message all promised. Only the ABSENT case
# reached the cold default, which is exactly the case that was tested — the
# unrecognised-value path was asserted from reading the code and never run.
# Inverting it makes the closed set the thing that must be maintained, so a new
# upstream value fails safe instead of silently.
WARM_SOURCES = {"resume", "compact", "fork"}


def _log(rec: dict) -> None:
    try:
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(LOG, "a") as f:
            f.write(json.dumps(rec) + "\n")
    except Exception:
        pass  # telemetry must never be the thing that breaks a boot


def _present(rel: str) -> bool:
    """A REGULAR FILE at the path, not merely something at the path.

    `os.path.exists` returns true for a directory, so a moved document whose old
    pathname was reused by a directory would print as a live read and be omitted
    from both warnings (Codex, fm #992 R2, P2). That is weaker than the
    `tools/check_doc_routes.py` discipline this hook's docstring claims to
    share — that checker uses `Path.is_file()` — so the claim was wrong before
    this line was.
    """
    return os.path.isfile(os.path.join(REPO, rel))


def _missing_note(missing: list[str]) -> str:
    """The moved-read warning. Shown on EVERY start, warm ones included.

    Warm starts dropped this in the first version (Codex, fm #992, P2): the list
    was computed and then used only by the cold block, so a resumed session was
    handed `docs/current-state.md` as a live pointer even when it had moved.
    A dead route is worse on a resume than on a cold start, because a resumed
    session has more reason to trust a path it already used.
    """
    if not missing:
        return ""
    return (
        "\n\n⚠ " + str(len(missing)) + " orientation path(s) do not exist at "
        "this HEAD: " + ", ".join(missing) + ". Do not silently substitute a "
        "similar file — a moved read is a defect in the front door, and "
        "recording it is worth more than compensating for it."
    )


def _root_note() -> str:
    """Report a different root without assuming what else loaded there."""
    if not SESSION_ROOT or os.path.realpath(SESSION_ROOT) == os.path.realpath(REPO):
        return ""
    return (
        f"\n\nSESSION ROOT IS NOT THIS REPO - root is {SESSION_ROOT}. "
        f"Fleet paths resolve under {REPO}. Verify which instructions, skills "
        "and hooks loaded in the actual session root."
    )


def _cold_block(missing: list[str]) -> str:
    route = ("README.md is missing. Verify the Fleet checkout before routing."
             if "README.md" in missing else "Start at README.md and choose the task route.")
    lines = [
        f"COLD ORIENTATION - Fleet Manager SessionStart ran. {route}",
        "Product work: open the project entry, then verify the product's own "
        "instructions, current state, queue, owner feedback, open PRs, claims "
        "and recent cards. The product owns implementation and release.",
        "Shared policy, estate planning or a proposed migration: use README's "
        "full estate review. Fleet Manager remains the working hub. Replacement "
        "is deferred indefinitely (D-0044, OD-27).",
        "Identify the owner, current task, authoritative source and next check. "
        "Record a wrong turn in the session card.",
    ]
    if any(path in missing for path in READS):
        lines.append("Route diagnostics (only missing estate paths):")
        lines.extend(f"{path}  MISSING AT THIS HEAD" for path in READS if path in missing)
    return "\n".join(lines) + _missing_note(missing) + _root_note()


def _warm_block(source: str, missing: list[str]) -> str:
    what = ("context was just compacted" if source == "compact"
            else "this session continues earlier context")
    return (
        f"SESSION RESUMED ({source}) - {what}. Recheck the current writer, "
        "head, claims and holds before continuing. Verify the Fleet README is present "
        "before using its task route. Product repositories own their "
        "queues and release rules. Fleet Manager remains the working hub "
        "(D-0044, OD-27)."
    ) + _missing_note(missing) + _root_note()


def rec(**kw) -> None:
    """One log line, timestamped. EVERY exit from main() goes through this."""
    _log({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **kw})


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        # Malformed or absent stdin is not a reason to spend a boot on a
        # traceback. Logged, because an unlogged skip is the defect this file's
        # header is about.
        return rec(skip="bad-stdin")

    # Valid JSON of the WRONG SHAPE parses fine and then raises downstream:
    # `[]` has no .get, `{"source": 1}` has no .lower. Both used to escape to
    # the module-level BaseException handler, which exits 0 WITHOUT logging — so
    # an upstream schema change would look exactly like a hook that never ran,
    # in a file whose own header calls that the false guardrail (Codex, fm #992
    # R2, P2). Shape is checked here; anything else that raises is caught and
    # logged by the wrapper below.
    if not isinstance(data, dict):
        return rec(skip="bad-payload", payload_type=type(data).__name__)

    raw = data.get("source")
    if raw is not None and not isinstance(raw, str):
        # Not fatal — an unreadable source is just an unknown one, and unknown
        # is cold. Recorded so a schema change is visible rather than assumed.
        rec(note="non-string-source", source_type=type(raw).__name__)
        raw = None
    # NO .lower() before the WARM_SOURCES test. Lower-casing widened the warm set
    # past the documented values — "RESUME" and "Resume" took the warm path while
    # the contract says the closed set is those exact strings and everything else
    # is cold (Codex, fm #992 R3, P2). It fails in the wrong direction: the whole
    # asymmetry argument is that an unrecognised value must get the FULL
    # contract, and a cased variant is an unrecognised value until upstream says
    # otherwise. Costing a resume extra context is the safe error here.
    source = raw or "unknown"

    missing = [p for p in READS if not _present(p)]
    missing += [p for p in COMPANIONS if not _present(p)]

    # COLD is the default: warm is the closed set, everything else falls to the
    # full contract. Under-injecting on a real cold start loses the orientation
    # this hook exists to deliver; over-injecting on a warm one costs extra
    # context. The asymmetry picks the default, and stating WARM as the closed
    # set is what makes an unrecognised value fail safe — see WARM_SOURCES.
    cold = source not in WARM_SOURCES
    text = _cold_block(missing) if cold else _warm_block(source, missing)

    rec(session=data.get("session_id"), source=source, cold=cold,
        missing=missing, chars=len(text), repo=REPO,
        session_root=SESSION_ROOT,
        root_moved=bool(SESSION_ROOT) and
        os.path.realpath(SESSION_ROOT) != os.path.realpath(REPO))

    # SessionStart adds plain-text stdout to the session's context — NOT the
    # JSON decision object the tool-time events use. Verified against
    # code.claude.com/docs/en/hooks 2026-08-31: "The exceptions are
    # UserPromptSubmit, UserPromptExpansion, SessionStart, and PostModelSwitch,
    # where Claude Code adds plain-text stdout as context that Claude can see
    # and act on." Printing a JSON blob here would deliver the braces as prose.
    print(text)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, SystemExit):
        # Deliberate termination is not a defect, and fail-open is a promise
        # about bugs — not a licence to outlive the process that owns us.
        # owner_review.py learned this the expensive way (2026-08-08).
        raise
    except BaseException as exc:
        # BaseException rather than Exception: MEASURED 2026-08-08 in this
        # directory, a native panic (PanicException -> BaseException -> object)
        # escaped a narrower catch and the hook exited 1. A SessionStart hook
        # that exits non-zero starts the session with an error notice.
        #
        # And it LOGS before it swallows. Until fm #992 R2 this was a bare
        # `pass`, which made the contract three lines above ("every firing is
        # countable, including the skips") false for exactly the population that
        # matters — an unanticipated crash. That is the same defect this file's
        # header criticises owner_review.py for, shipped in the file criticising
        # it. `rec` has its own try, so a broken log cannot resurrect the crash.
        try:
            rec(skip="crashed", error=f"{type(exc).__name__}: {exc}"[:300])
        except BaseException:
            pass
    sys.exit(0)
