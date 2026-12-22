# 2026-12-22 — superbot + repo order: continuation prompt, and two corrections (record only)

> **Status:** `complete`

- **📊 Model:** claude · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXYbLXWiVb3EqmWMeDH](https://claude.ai/code/session_01QRypXYbLXWiVb3EqmWMeDH) · "SuperBot P1 fixes from live test"

**Second records PR this session, stated reason:** the owner asked for this prompt after fm #1071 had
merged.

## Mission

Owner, live: *"You can make a continuation prompt for the next claude session to improve the bot
further and to order the repos a bit moree etc."*

## What happened

- `docs/prompts/2026-12-22-superbot-and-repo-order-continuation.md`: the prompt. Preflight at superbot
  `dbf2ad8` and fm `dd8fba8`.
- Measured for it: 29 repositories in `list_repos` against 28 rows in `docs/ESTATE.md`
  (`mornight-library` is the missing one); 34 superbot PRs merged since 1 December while the front
  doors say FROZEN; 1 of 82 form submit handlers opens a second form; 17 open PRs; 148 and 51 branches.
- Two mistakes of mine corrected: the number of Codex rounds, and why the `do-not-automerge` label did
  not hold sb #2501 and #2502 (`.sessions/2026-12-21-superbot-live-test-3-fixes.md`).

## Correction (same session, after merge)

The first version of the prompt told the next session to run `tools/estate_activity.py refresh`. A test
run showed that it writes the card names of private repositories into the public
`docs/activity/estate-log.md` (`mornight-library`: 0 lines there now, 10 after the run). The output was
discarded, not committed. The prompt now says to fix the tool first.

## What "order" means (same session, after merge)

Owner, live: *"I mean, make things easier to find and in a more logical place etc, wherever
applicable."* Recorded in `docs/decisions.md` (the last entry). The prompt gained a step for it, with
counts from both main branches: 100 finished plans at the top level of superbot's `docs/planning/`, 93
of them not mentioned in `disbot/`; 65 files directly in this repo's `docs/`, 18 of them dated.

Corrected after that merge: the prompt said superbot's map pages compete with its start page. That came
from their file names. Opened, each has its own job, scripts and the read-only `.claude/CLAUDE.md` name
them, and `repo-sector-map.md` is the owner's own three-tap route. The prompt now leaves them alone.

Owner, live, asked whether to shorten the public log entry about a private repository: *"Shorten log
entry"*. The 2026-12-18 entry in `docs/activity/off-repo-log.md` now only says that work happened.

## Close-out

- Layer-2 handoff: docs/repos/superbot/README.md, the third live test thread gains the "Next" pointer
  and the rule for what holds a PR.
- Capability delta: none new.
- ⚑ Inference in the prompt: superbot is described as no longer frozen. It is marked there as his to
  correct.
- ⟲ Previous-session review: fm #1071 recorded a cause ("auto-merge already armed") without reading the
  event log. The stop hook's question made the check happen; the log showed the opposite order.
- 💡 Session idea: let `scripts/check_estate_index.py` compare its rows with the account's live
  repository list, so a new repository can't stay invisible for weeks.
