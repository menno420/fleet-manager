# 2026-12-22 — finished pages out of docs/, and folders that say what they are for

> **Status:** `complete`

- **📊 Model:** claude · high · mechanical refactor
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXXLN6VBJ5djgAyRq4r](https://claude.ai/code/session_01QRypXXLN6VBJ5djgAyRq4r) · "SuperBot and repo order continuation"

💡 Session idea: before moving a page, ask who links to it from outside the repository. The tool sees
every link inside. Only reading found the one that mattered: a page the final EAP mail cites.

## Previous-session review

fm #1078 landed the move tool. Its first real use here showed one gap: `control/inbox.md` may only be
appended to, and the gate refused the rewritten lines. They are plain text, not links, so they were
put back as they were.

## Mission

Step 3 of `docs/prompts/2026-12-22-superbot-and-repo-order-continuation.md` for this repository.
A PR of its own because the prompt sets one PR for the tool, then one per repository.

## What happened

- **13 of the 14 finished dated pages moved** from `docs/` to `docs/archive/`, with 176 mentions
  rewritten in 58 files. Each was read first; none is still acted on. Their status is now
  `historical`, so five of them no longer pose as documents waiting for the owner.
- **One stays:** `docs/fleet-inconsistencies-2026-07-13.md`. The final EAP mail links to it by its web
  address, and that mail may already be sent.
- **13 folders gained two lines**: what belongs here, and what does not. `docs/activity/` and
  `docs/owner-comments/` already said so.
- **`docs/repo-navigation-map.md`** was the kit's unfilled template. It now points to `docs/MAP.md`.

## What the next session should know

- Raw evidence (`docs/findings/data/`, `.csv`, `.tsv`, `.jsonl`) still names the old paths on purpose:
  it records what a run saw. `docs/archive/README.md` says where each page went.
- Editing old session cards makes the gate pick one of them as "the" card. The added-card lane still
  reads yours, so an unfinished card still holds the PR.
