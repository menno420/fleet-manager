# 2027-01-01 — SuperBot: release the held work

> **Status:** `complete`

- **📊 Model:** claude · medium · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXZV6mG5RUhNcPoKis5](https://claude.ai/code/session_01QRypXZV6mG5RUhNcPoKis5) · "Fleet-manager and superbot current state"

Owner, live: orient in both repositories, then release everything unreleased in SuperBot and find out why it sat.

## Closeout

- SuperBot: sb#3008 (`2ab826f5`) and sb#3009 (`ab907e41`) merged; Railway reported SUCCESS for the worker at each, and the
  boot logs show a login and no errors. Nothing was tried in Discord; the list to try is on superbot#2838.
- Not released, with reasons per PR: superbot `.sessions/2027-01-01-release-remaining.md`.
- Here: `OQ-SUPERBOT-HELD-DRAFTS-2026-12-31` rewritten, a thread in `docs/repos/superbot/README.md`, owner index regenerated.
- Codex: none on this records-only PR ([D-0019]); one clean round on each SuperBot release.
- Capability delta: null
- Layer-2 handoff: docs/repos/superbot/README.md — the held work released

⚑ I recommended the role stack stay held from its handoff text alone. Running it found the real reason: it ignores the
default of `time_roles_stack`.

💡 Session idea: show the age of the oldest green, unmerged PR per repository in `docs/activity/`, so a pile is seen early.

## Previous-session review

The 31 December card listed its held drafts with heads, order and the one conflict, which is why six of them could be
released in one sitting. It held them on a branch prefix that auto-merge ignores, which is also why they sat.
