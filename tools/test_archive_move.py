#!/usr/bin/env python3
"""Tests for tools/archive_move.py, each against a real temporary git repository."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archive_move as am  # noqa: E402

OLD = "docs/planning/old-plan.md"
NEW = "docs/archive/planning/old-plan.md"


def make_repo(root: Path, files: dict[str, str], name: str = "me/app") -> Path:
    root.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "remote", "add", "origin", f"https://github.com/{name}.git"], check=True)
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(text.encode())
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    return root


class ArchiveMove(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def run_tool(self, repo: Path, *extra: str, files: tuple[str, ...] = (OLD,)) -> tuple[int, str]:
        out = StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            code = am.main([*files, "--to", "docs/archive/planning", "--repo", str(repo), *extra])
        return code, out.getvalue()

    def moved(self, files: dict[str, str], *extra: str) -> tuple[Path, str]:
        """Move OLD in a repository holding ``files`` and return it."""
        repo = make_repo(self.tmp / "app", {OLD: "# Old\n", **files})
        code, out = self.run_tool(repo, "--apply", *extra)
        self.assertEqual(code, 0, out)
        return repo, out

    def after(self, text: str, path: str = "docs/index.md") -> str:
        repo, _ = self.moved({path: text})
        return (repo / path).read_text()

    def test_a_dry_run_writes_nothing(self):
        repo = make_repo(self.tmp / "app", {OLD: "# Old\n", "docs/index.md": "[p](planning/old-plan.md)\n"})
        code, out = self.run_tool(repo)
        self.assertEqual(code, 0, out)
        self.assertIn("dry run", out)
        self.assertTrue((repo / OLD).exists())
        self.assertEqual((repo / "docs/index.md").read_text(), "[p](planning/old-plan.md)\n")

    def test_the_file_is_gone_from_its_old_place_and_leaves_no_stub(self):
        repo, _ = self.moved({})
        self.assertFalse((repo / OLD).exists())
        self.assertEqual((repo / NEW).read_text(), "# Old\n")
        self.assertIn(NEW, am.tracked(repo))

    def test_links_are_rewritten_relative_to_the_file_they_are_in(self):
        self.assertEqual(self.after("[p](planning/old-plan.md#part)\n"), "[p](archive/planning/old-plan.md#part)\n")

    def test_every_link_form(self):
        text = ('[a](./planning/old-plan.md "Title") [b](<planning/old-plan.md>)\n'
                '<a href="planning/old-plan.md">c</a>\n[d]: planning/old-plan.md\n')
        self.assertEqual(self.after(text),
                         '[a](./archive/planning/old-plan.md "Title") [b](<archive/planning/old-plan.md>)\n'
                         '<a href="archive/planning/old-plan.md">c</a>\n[d]: archive/planning/old-plan.md\n')

    def test_a_link_whose_text_is_the_path_changes_in_both_places(self):
        self.assertEqual(self.after("[`planning/old-plan.md`](planning/old-plan.md)\n"),
                         "[`archive/planning/old-plan.md`](archive/planning/old-plan.md)\n")

    def test_a_sibling_in_the_old_folder(self):
        self.assertEqual(self.after("see [p](old-plan.md)\n", "docs/planning/README.md"),
                         "see [p](../archive/planning/old-plan.md)\n")

    def test_paths_in_code_and_data(self):
        self.assertEqual(self.after('PLAN = "docs/planning/old-plan.md"  # docs/planning/old-plan.md:12\n', "tools/x.py"),
                         f'PLAN = "{NEW}"  # {NEW}:12\n')

    def test_the_moved_files_own_links_still_work(self):
        repo, _ = self.moved({
            OLD: "[s](../sub/a.md) [n](next.md) [d](../sub/) [me](old-plan.md) [web](https://x.y/z)\n",
            "docs/sub/a.md": "a\n", "docs/planning/next.md": "n\n"})
        self.assertEqual((repo / NEW).read_text(),
                         "[s](../../sub/a.md) [n](../../planning/next.md) [d](../../sub/) "
                         "[me](old-plan.md) [web](https://x.y/z)\n")

    def test_two_files_that_link_to_each_other_move_together(self):
        repo = make_repo(self.tmp / "app", {OLD: "[b](b.md)\n", "docs/planning/b.md": "[a](old-plan.md)\n"})
        code, out = self.run_tool(repo, "--apply", files=(OLD, "docs/planning/b.md"))
        self.assertEqual(code, 0, out)
        self.assertEqual((repo / NEW).read_text(), "[b](b.md)\n")
        self.assertEqual((repo / "docs/archive/planning/b.md").read_text(), "[a](old-plan.md)\n")

    def test_this_repositorys_own_web_links(self):
        main = "https://github.com/me/app/blob/main/"
        self.assertEqual(self.after(f"[p]({main}{OLD})\n"), f"[p]({main}{NEW})\n")

    def test_what_must_not_change(self):
        text = (f"[pinned](https://github.com/me/app/blob/0123abc/{OLD})\n"
                f"[theirs](https://github.com/me/other/blob/main/{OLD})\n"
                f"`git show 0123abcdef:{OLD}`\n"
                "the file old-plan.md, a very-old-plan.md and docs/planning/old-plan.mdx\n"
                "`other/docs/planning/old-plan.md`\n")
        repo, out = self.moved({"docs/index.md": text})
        self.assertEqual((repo / "docs/index.md").read_text(), text)
        for reason in ("pinned", "another repository", "a bare file name"):
            self.assertIn(reason, out)

    def test_a_dead_link_that_meant_the_file_is_repaired(self):
        self.assertEqual(self.after("[p](docs/planning/old-plan.md)\n", "notes/log.md"),
                         "[p](../docs/archive/planning/old-plan.md)\n")

    def test_windows_line_endings_survive(self):
        repo, _ = self.moved({"docs/index.md": "a\r\n[p](planning/old-plan.md)\r\n"})
        self.assertEqual((repo / "docs/index.md").read_bytes(), b"a\r\n[p](archive/planning/old-plan.md)\r\n")

    def test_it_refuses_an_untracked_file_and_a_taken_name(self):
        repo = make_repo(self.tmp / "app", {OLD: "a\n", NEW: "b\n"})
        self.assertEqual(self.run_tool(repo, "--apply")[0], 1)
        self.assertEqual(self.run_tool(repo, "--apply", files=("docs/none.md",))[0], 1)
        self.assertEqual((repo / OLD).read_text(), "a\n")

    def test_it_refuses_a_file_the_guarded_folder_mentions(self):
        repo = make_repo(self.tmp / "app", {OLD: "a\n", "bot/x.py": "# see old-plan\n"})
        code, out = self.run_tool(repo, "--apply", "--refuse-if-mentioned-in", "bot")
        self.assertEqual(code, 1)
        self.assertIn(OLD, out)
        self.assertTrue((repo / OLD).exists())

    def test_a_record_left_on_request_is_reported(self):
        repo, out = self.moved({"log.jsonl": f'{{"p": "{OLD}"}}\n'}, "--leave", "*.jsonl")
        self.assertEqual((repo / "log.jsonl").read_text(), f'{{"p": "{OLD}"}}\n')
        self.assertIn("left on request", out)

    def test_leaving_a_page_whose_link_would_die_is_refused(self):
        repo = make_repo(self.tmp / "app", {OLD: "a\n", "docs/index.md": "[p](planning/old-plan.md)\n"})
        code, out = self.run_tool(repo, "--apply", "--leave", "docs/index.md")
        self.assertEqual(code, 1)
        self.assertIn("docs/index.md", out)
        self.assertTrue((repo / OLD).exists())

    def test_code_that_globs_the_folder_is_listed(self):
        _, out = self.moved({"scripts/check.py": 'for p in ROOT.glob("docs/planning/*.md"): ...\n'})
        self.assertIn("scripts/check.py: names the folder docs/planning", out)

    def test_another_checkout_is_fixed_too(self):
        text = (f"[p](https://github.com/me/app/blob/main/{OLD}) `app/{OLD}` app `{OLD}`\n"
                "[ours](docs/planning/ours.md) `docs/planning/ours.md`\n")
        hub = make_repo(self.tmp / "hub", {"a.md": text, "docs/planning/ours.md": "x\n"}, "me/hub")
        self.moved({"docs/planning/ours.md": "y\n"}, "--also", str(hub))
        self.assertEqual((hub / "a.md").read_text(), text.replace(OLD, NEW))

    def test_another_checkouts_path_without_a_repository_is_left_and_listed(self):
        # Several repositories can have the path; app-next is not app.
        text = f"every repository has `{OLD}`; app-next `{OLD}`\n"
        hub = make_repo(self.tmp / "hub", {"a.md": text}, "me/hub")
        _, out = self.moved({}, "--also", str(hub))
        self.assertEqual((hub / "a.md").read_text(), text)
        self.assertIn(f"a.md: `{OLD}` names no repository", out)

    def test_a_path_pinned_to_a_commit_is_left(self):
        text = (f"app `{OLD}` @ `9b35fc46` and `app/{OLD}@53fb5ef`\n"
                f"[app `{OLD}`](https://github.com/me/app/blob/{'a' * 40}/{OLD})\n")
        hub = make_repo(self.tmp / "hub", {"a.md": text}, "me/hub")
        self.moved({"docs/here.md": text}, "--also", str(hub))
        self.assertEqual((hub / "a.md").read_text(), text)

    def test_another_checkouts_own_file_of_the_same_path_is_left(self):
        hub = make_repo(self.tmp / "hub", {"a.md": f"`{OLD}` [p]({OLD})\n", OLD: "theirs\n"}, "me/hub")
        self.moved({}, "--also", str(hub))
        self.assertEqual((hub / "a.md").read_text(), f"`{OLD}` [p]({OLD})\n")


if __name__ == "__main__":
    unittest.main()
