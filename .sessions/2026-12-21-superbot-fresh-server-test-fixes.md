# 2026-12-21 — superbot fresh-server test fixes, batches 1–4 (record only)

> **Status:** `complete`

- **📊 Model:** opus-5 · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXZbCchTkRD6TwHVYxM](https://claude.ai/code/session_01QRypXZbCchTkRD6TwHVYxM) · "SuperBot ChatGPT test issues"

💡 Session idea: a nightly smoke script that runs the "re-check" steps from these four cards
against the test server, so a fresh-server regression shows up without a manual pass.

## Previous-session review

The last superbot thread (sb #2477, AI persona) changed the prompt policy only. This session's
batch 2 touches the natural-language trigger and provider resolution, not the persona text.

## Mission

Owner, before going offline: fix the most important problems from ChatGPT's 2026-12-20 end-to-end
test in a fresh server. Do privacy first, then broken behaviour, then mess. One focused PR per batch,
with regression tests, and confirm each deploy before the next merge.

## What happened

The work is in superbot, in sb #2482 (privacy), #2483 (AI), #2484 (broken commands) and #2485 (setup
consistency). Details are in that repo's `.sessions/2026-12-20-test-report-b{1..4}-*.md`. This repo
gets one thread entry in `docs/repos/superbot/README.md`.

## Outcome

All four PRs merged on green CI. Each Railway deploy was read directly through GraphQL: SUCCESS,
every cog loaded, no tracebacks (55ca8542, cf7d8911, e25d5c21, d3288678). Codex reached its usage
limit after #2483's first round, so #2483–#2485 carry a disclosed Gemini-verified residue. This
record PR is docs-only, so no Codex round ([D-0019]).
