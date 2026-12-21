# 2026-12-21 — superbot: !settings reaches everything; reaction roles without a message ID (record only)

> **Status:** `complete`

- **📊 Model:** opus-5 · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXZbCchTkRD6TwHVYxM](https://claude.ai/code/session_01QRypXZbCchTkRD6TwHVYxM) · "SuperBot ChatGPT test issues"

💡 Session idea: an invariant test that walks every `SUBSYSTEMS` entry with a persisted setting,
slot or panel, and fails if `!settings` can't reach it. The reachability exceptions file would
then be the only way to opt out, so the next feature can't silently miss Settings.

## Previous-session review

The previous record (`2026-12-21-superbot-fresh-server-test-fixes.md`, batches 1–4) is accurate.
I checked one interaction: batch 4's voice-capable counter picker is untouched. Counters declare
no binding slot, and the new slot picker (text/news channels) covers only the six subsystems that
do: ai, btd6, economy, logging, proof_channel and xp. The Codex-quota residue still stands for
#2483–#2485. This session's Codex
rounds ran on #2486 and #2487 only.

## Mission

Owner, live, after batches 1–4: settings were reachable only through one path each, and
"`settings` itself did not cover all the settings". Also, work on the role items in the report.

## What happened

The work is in superbot: sb #2486 (Settings reach-all) and sb #2487 (reaction roles). Details are
in that repo's `.sessions/2026-12-21-settings-reach-all.md` and
`.sessions/2026-12-21-reaction-roles-entry.md`. This repo gets one thread entry in
`docs/repos/superbot/README.md`.

## Outcome

Both PRs merged on green CI, one after the other. Each Railway deploy was read through GraphQL
before the next step: SUCCESS, 60 cogs loaded, no tracebacks (`06c110d1`, `ef7751ac`). Codex
answered this time. #2486 took 2 rounds (two real findings fixed, then clean); #2487 took 1 clean
round. This record PR is docs-only, so no Codex round ([D-0019]).
