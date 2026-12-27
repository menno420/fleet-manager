# Working together

> **Status:** `reference` · TASK · [Map](../MAP.md)

Use this shared route for Fleet work. Product repositories own their own requirements. [Constitution](../../CONSTITUTION.md) and [decisions](../decisions.md) govern Fleet. Surface adapters explain differences in access.

## Before writing

1. Say what success looks like in plain language. Confirm supervision, actual access, working folder, remote, base and evidence. Verify current facts before relying on a handoff. Handle reversible details independently.
2. Check [open PRs](https://github.com/menno420/fleet-manager/pulls), [Fleet cards](../../.sessions/README.md), overlapping paths and [owner feedback](../owner-comments/README.md). Name a single writer per concern. Coordinate shared generators, migration numbers, test environments and screen use.
3. For Fleet, commit the [in-progress card](../../.sessions/README.md) first and open a ready PR immediately. Together they claim scope. Preserve the old control files for compatibility. Avoid parallel trackers.
4. Keep credentials and private evidence out of Git. Ask before unapproved destructive, paid, privacy, access or live actions. Age and clean status never authorize deletion. For finished records check [archive rules](../archive/README.md).

## Laptop and cloud

On Windows use native PowerShell. Read OneDrive's applicable adapter and Hub README. Check `Hub/chatgpt-capabilities.md` for GPT or `Hub/capabilities.md` for Claude. Inspect the latest relevant `Hub/sessions/` entry and `Hub/tools/claims.ps1` report. Verify every root independently. A restricted process list can hide a live writer. Keep unattended sessions away from the screen, browser, keyboard and mouse.

A local claim protects a checkout. A PR signals development scope. Cleanup requires separate authority. Before takeover verify the outgoing release, worktree, actual index, common Git store, local changes and unpushed work. Preserve unknown or interrupted work. Coordinate recovery with the owner. Never infer permission from an invisible PID. Shared stores can outlive individual trees.

Cloud work uses repository evidence. A prompt alone cannot establish machine isolation. Check [execution surfaces](../execution-surfaces.md) and the [capability ledger](../CAPABILITIES.md) for prior measurements. Verify access again. Keep laptop-only records in the Hub.

## Handoff

Update the existing PR and card with writer, task, base and head, affected paths, shared resources, checks at that revision, holds and next actor. Record acknowledgement before changing writers. Keep machine details local. Update [the relevant thread](../repos/README.md) for material changes. Use [off-repo activity](../activity/README.md) only for work without a repository card.

## Review and merge

Follow the [landing procedure](../../.claude/skills/session-close/SKILL.md). Check the actual diff against the request, independent evidence and applicable holds.

- [Decision 19](../decisions.md) requires a GitHub Codex round for executable or binding changes and large documentation changes (over five files or over 200 added lines under `docs/`). For small records use the lighter verification route there. Review substantive changes independently.
- Request review on the ready revision while the card still holds the gate. Read inline findings and verify fixes. [Decision 39](../decisions.md) caps requests at three. Record the reviewed SHA and any allowed later changes. Resolve consequential findings before proceeding.
- Run `python3 bootstrap.py check --strict` where available. In a connector session inspect the relevant Actions job and disclose checks that could not run. An in-progress card hold is expected only before completion. Complete the card last, verify checks on the final revision and merge approved work unless held. Confirm inclusion on main.
- Report evidence, remaining risks and next actor in chat. Separate merge, deployment, activation and live acceptance. Restore temporary changes and release only your own confirmed claims.

## Other conventions

[Adversarial review](adversarial-review.md) is a proposal. [Outbox rollover](outbox-rollover.md) concerns retired records. [Earlier provider routing](vertex-first-for-gemini.md) must be read with [decision 20](../decisions.md). See [provider records](../providers/README.md). Check current access and cost authority before any provider call. [August audit](../audits/2026-08-10-full-read/raw/gists.tsv).
