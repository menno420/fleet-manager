# 2026-12-22 — a tool that moves a file and rewrites every link to it

> **Status:** `complete`

- **📊 Model:** claude · high · feature build
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXXLN6VBJ5djgAyRq4r](https://claude.ai/code/session_01QRypXXLN6VBJ5djgAyRq4r) · "SuperBot and repo order continuation"

💡 Session idea: let the tool that changes many files prove itself on the real target before it is
merged. The dry run on superbot found a case no test had: a link that was already dead and pointed at
a moved file. It is now repaired, and has a test.

## Previous-session review

This session's own first card (fm #1077) corrected the front doors by hand, five files that repeated
one word. The moves ahead touch hundreds of lines across two repositories; by hand is not an option.

## Mission

Step 3 of `docs/prompts/2026-12-22-superbot-and-repo-order-continuation.md`: files may move to a
logical place ([D-0043]), and only through a tool that finds every mention, rewrites it, then moves
the file. A separate PR from #1077 because the prompt sets one PR for the tool, then one per repo.

## What happened

- `tools/archive_move.py`, 20 tests on real temporary repositories, wired into the local gate and listed
  in `tools/README.md`. A hook points at it when a session types `git mv` or `mv` on a document.
- Tried on a throwaway copy of superbot: 93 finished plans, 1,020 mentions in 284 files. Its own
  link check stayed clean and its 1,328 docs and script tests passed.

## What the next session should know

- It works on tracked files only, so commit or stage first.
- "read by hand" is not a formality: it lists code that globs the folder a file leaves, which no
  rewrite can judge.
- `--also PATH` treats a path without a repository name as the moved file only when that checkout has
  no file at the same path, and lists each one it took that way.
