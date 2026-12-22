# 2026-12-21 — superbot: ChatGPT's third live test, fixed in three batches (record only)

> **Status:** `complete`

- **📊 Model:** claude · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXYbLXWiVb3EqmWMeDH](https://claude.ai/code/session_01QRypXYbLXWiVb3EqmWMeDH) · "SuperBot P1 fixes from live test"

💡 Session idea: when a report names one screen, list every place that writes the same setting
before fixing it. That turned one ticket finding into three fixes and one uwulock finding into a
fix that also covers reset and the dashboard.

## Previous-session review

The continuation prompt (`2026-12-21-superbot-live-test-3-prompt.md`) had traced two root causes in
the code before handing off, uwulock and the 420 egg. Both were right, and both were fixed without
looking for them again.

## Mission

Owner: fix the findings from ChatGPT's third live test, P1s first, in the report's own three next
fixes. One focused PR per batch, each with regression tests, and each deploy read healthy before the
next merge.

## What happened

The work is in superbot sb #2501 (ticket transcripts, `#proof` permissions), sb #2502 (uwulock off
switch, 420 egg, giveaway switch) and sb #2503 (time roles, Word Chain, setup wizard, message
picker). Details are in that repo's `.sessions/2026-12-21-live-test-3-{privacy,off-switches,configuration}.md`.
This repo gets one thread entry in `docs/repos/superbot/README.md`, an update to
`OQ-SUPERBOT-LIVE-PICKS`, and the consumed mark on the continuation prompt.

## Outcome

All three merged on green CI, each deploy read healthy before the next merge: `eb8ffb6a`, `710535aa`,
`2086593a` (SUCCESS, 61 cogs, 0 errors). Codex: four P1s on the first batch and three P2s on the second, all real
and fixed; the third was clean. Five rounds in total across the three PRs (two, one, two). Restart recovery, blocked in
the live test, was shown to work with the sandbox test bot. This record PR is docs-only, so no Codex
round ([D-0019]).

## What the next session should know

- The `do-not-automerge` label only stops auto-merge if it is on the PR when it opens. On sb #2501 and
  #2502 it was added a few seconds after opening, and both merged with it on, the moment CI went
  green. The unfinished session card is what holds a PR. *(Corrected 2026-12-22: this line first
  blamed auto-merge "already being armed"; the event log shows the label came first.)*
- The new screens were not clicked through in Discord. The re-test should cover the ten findings, plus
  what an ordinary member sees, which needs a second account.
- A restart test needs no user: seed the state with the bot's own services under the sandbox token,
  exit, then boot `bot1.py` and compare the channel over REST. Register the cog's settings schemas in
  the seed, or every setting reads as its default.
