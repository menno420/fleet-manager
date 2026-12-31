# 2026-12-31 — SuperBot overnight: independent verification lane

> **Status:** `complete`
- **📊 Model:** Claude
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXUvys1QmqfSYN4bGAX](https://claude.ai/code/session_01QRypXUvys1QmqfSYN4bGAX) · "SuperBot overnight role ownership and multiplayer reliability"

About to run: adversarial review of SuperBot's held role-ownership stack
(#2960–#2965) and independent multiplayer, logging, permissions, recovery and
Work/XP lanes, beside GPT's QA39 claim. Every SuperBot PR stays held. Product
records live in `menno420/superbot` (issue #2838); this card only points there.

## Closeout

- SuperBot, all held drafts: #2967, #2969, #2971, #2973, #2975, #2976, #2977, #2979, #2981. Handoff with heads:
  superbot#2838 (comment 8268483586). Nothing merged, deployed, activated or live tested.
- Here: `OQ-SUPERBOT-HELD-DRAFTS-2026-12-31` in `docs/owner-queue.md`, and a thread in `docs/repos/superbot/README.md`.
- Verify (SuperBot, scratch tree: #2980 plus eight of the nine, #2971 included): 21990 passed, 13 failed, 29 skipped,
  9 xfailed; 11 of the 13 are expected-failure probes that now pass, 2 were my own test fixtures, fixed in #2973.
- Capability delta: `code-quality.yml` can be dispatched on a non-`main`-base branch with `gh api`.
- Codex: none on this records-only PR ([D-0019]).
- Layer-2 handoff: docs/repos/superbot/README.md — overnight verification thread added

⚑ I told the owner three adventure tests did not reproduce on `main`. Wrong: they fail there on a second run against
the same database (leftover `game_xp` rows). Corrected in the session.

💡 Session idea: SuperBot's database tests should start each run from empty reward tables, so a re-used local
database cannot fail tests that pass in CI. Groomed forward: the 29 December idea of one table of held PRs and their
files is what the #2838 handoff table now does by hand.

## Previous-session review

The 29 December game-wave card named what it had not verified, which made it safe to build on. Its held-PR list was a
snapshot and had moved by tonight.
