#!/usr/bin/env python3
"""Tests for tools/estate_activity.py — above all, that nothing private is published."""

from __future__ import annotations

import base64
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import estate_activity as ea

TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
PUSHED = f"{TODAY}T00:00:00Z"
LONG_AGO = "2026-01-01T00:00:00Z"
CARD = "# A card\n\n> **Status:** `complete`\n\n- **📍 Venue:** cloud-container\n"


def repo(name: str, *, private=False, pushed=PUSHED, **extra) -> dict:
    return {"name": name, "archived": False, "private": private,
            "pushed_at": pushed, "default_branch": "main", **extra}


class FakeGitHub:
    """One card per repository, named after the repository, and a call log."""

    def __init__(self, repos: list[dict], *, blocked: tuple[str, ...] = ()) -> None:
        self.repos, self.blocked, self.calls = repos, blocked, []

    def get_all(self, path: str, cap: int = 20):
        self.calls.append(path)
        return self.repos if path.startswith("/user/repos") else []

    def get(self, path: str):
        self.calls.append(path)
        name = path.split("/")[3]
        if name in self.blocked:
            raise ea.NotReadable(path)
        if path.endswith("/git/trees/main"):
            return {"tree": [{"path": ".sessions", "type": "tree", "sha": "dir"}]}
        if path.endswith("/git/trees/dir"):
            return {"tree": [{"path": f"{TODAY}-work-in-{name}.md",
                              "type": "blob", "sha": "card"}]}
        return {"content": base64.b64encode(CARD.encode()).decode()}


def log(gh: FakeGitHub, account=None) -> str:
    return ea.render(*ea.collect(gh, 7, account), 7)


class PrivateRepositories(unittest.TestCase):
    def test_a_private_repository_is_never_read_or_named(self):
        gh = FakeGitHub([repo("open"), repo("secret", private=True)])
        text = log(gh)
        self.assertIn("work-in-open", text)
        self.assertNotIn("secret", text)
        self.assertFalse([c for c in gh.calls if "secret" in c])
        self.assertIn("1 private", text)

    def test_unknown_visibility_counts_as_private(self):
        unknown = repo("mystery")
        del unknown["private"]
        for value in (unknown, repo("mystery", private=None)):
            self.assertNotIn("mystery", log(FakeGitHub([repo("open"), value])))


class LimitedAccess(unittest.TestCase):
    def test_an_unreadable_repository_that_moved_is_reported_as_missing(self):
        text = log(FakeGitHub([repo("open"), repo("closed")], blocked=("closed",)))
        self.assertIn("INCOMPLETE", text)
        self.assertIn("`closed`", text)

    def test_one_that_did_not_move_can_hold_no_card_in_the_window(self):
        gh = FakeGitHub([repo("open"), repo("quiet", pushed=LONG_AGO)],
                        blocked=("quiet",))
        text = log(gh)
        self.assertNotIn("INCOMPLETE", text)
        self.assertIn("Not checked", text)


class SavedAccountList(unittest.TestCase):
    def load(self, data: dict) -> list[dict]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "account.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return ea.load_account(str(path))

    def test_it_replaces_the_account_wide_call(self):
        account = self.load({"repos": [
            {"full_name": "me/open", "visibility": "public", "pushed_at": PUSHED},
            {"full_name": "me/secret", "visibility": "private", "pushed_at": PUSHED},
            {"full_name": "me/old", "visibility": "public", "archived": True},
        ]})
        gh = FakeGitHub([])
        text = log(gh, account)
        self.assertIn("work-in-open", text)
        self.assertNotIn("secret", text)
        self.assertIn("the 1 PUBLIC, NON-ARCHIVED", text)
        self.assertFalse([c for c in gh.calls if c.startswith("/user/repos")])

    def test_a_list_that_cannot_be_trusted_is_refused(self):
        for bad in ({"repos": []},
                    {"repos": [{"full_name": "me/x"}]},  # no visibility
                    {"repos": [{"full_name": "me/x", "visibility": "public"}],
                     "has_more": True}):
            with self.subTest(bad), self.assertRaises(RuntimeError):
                self.load(bad)


if __name__ == "__main__":
    unittest.main()
