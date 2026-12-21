# 2026-12-21 — superbot: re-test findings fixed in four batches (record)

> **Status:** `complete`

- **📊 Model:** opus-5 · high · runtime bugfix
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXVZLProfiQaEN9LmEQ](https://claude.ai/code/session_01QRypXVZLProfiQaEN9LmEQ) · "SuperBot Retest 2026-12-21 findings fixes"

## Mission

Continuation prompt `docs/prompts/2026-12-22-superbot-retest-findings-continuation.md`: fix the
ChatGPT re-test report ("SuperBot Test 2026-12-21") in superbot. Roles first, then
settings/logging, then AI and the small items. One PR per batch, each deploy read before the next
merge.

💡 Session idea: a `deploy_read.py` in `tools/` that takes a commit SHA, waits for its Railway
deployment and prints status, cog count, login and error lines. This session wrote that script
four times in scratch; every superbot batch needs it before the next merge.

## Previous-session review

The previous record (`2026-12-21-superbot-retest-continuation.md`) wrote the prompt this session
ran. It held up:
- Its "measure production config before writing about it" lesson caught the real cause of the AI
  label mix-up: a set `AI_ROUTING_GENERAL_NL_ANSWER`.
- Its warning that `codex-final-review` counts toward the round cap was handled with the
  `do-not-automerge` label on every flip.

One miss: it called the BTD6 reply a "possible regression". The production log shows it was the
guard working as designed on an ungroundable answer.

## What happened

All in superbot; details are in that repo's `.sessions/2026-12-21-retest-b{1-roles,2-settings,3-ai,4-small}.md`.

| PR | Batch | Merge | Deploy | Codex |
|---|---|---|---|---|
| sb #2489 | roles | `9a38db1` | `f61fc45c` SUCCESS | round 1 clean |
| sb #2490 | settings/logging | `45ef87c` | `49483cd2` SUCCESS | round 1 clean |
| sb #2491 | AI labels + paragon floor | `99d0a51` | `197e3b74` SUCCESS | round 1 clean |
| sb #2492 | counting / Word Chain / setup | `d177227` | `f63ed5d3` SUCCESS | round 1: 2 P2 fixed; round 2 clean |

Each deploy was read from Railway's GraphQL API before the next disbot merge: 60 "Loaded cog"
lines, "Logged in as SuperBot#2055", 0 error or traceback lines.

This repo gets:
- the new thread in `docs/repos/superbot/README.md`;
- the ChatGPT re-check prompt `docs/prompts/2026-12-22-superbot-retest-chatgpt.md`, registered in
  `docs/prompts/README.md`, where the two prompts consumed today are marked consumed.

Layer-2 handoff: docs/repos/superbot/README.md — "re-test findings fixed" thread added (top)

## Owner asks (in the thread, not the queue)

⚑ Two decisions, both small and neither blocking:
- report #4: relabel or drop moderation deletes in the activity log;
- migrate `ai_guild_policy` rows pinned to `deterministic`.

They sit in the superbot thread's **Open** list, beside the image-moderation `403`, which matches
how this line of superbot sessions has carried owner asks.

## Outcome

Four superbot PRs merged and live. This record is fm #1063. Records-only: no Codex round ([D-0019] as amended
2026-09-02); flips on `python3 bootstrap.py check --strict` exit 0.

## Addendum (same session, after fm #1063)

Owner, live, with a screenshot: every level-up posted twice. Fixed in sb #2493: one message, in
the level-up channel if one is set, otherwise the economy log. Merge `4cbf066`. Railway deploy
`cdb9b252`: SUCCESS, 60 cogs, no errors. Codex was clean on round 1. The superbot thread is
updated. This was an extra PR because the owner's ask came after fm #1063 had already landed.

## Addendum 2 (same session, after fm #1064)

The owner asked what the "greed" bot does and how to replicate it, then said *"yes, build uwulock"*.
- Built as sb #2494, merge `86b44aa`. Railway deploy `12a5a220`: SUCCESS, 61 cogs, 0 errors, migration 105 applied,
  slash commands synced.
- Codex: round 1 found 4 × P2; round 2 found P1 + P2. All were fixed with regression tests.
- No round 3, by the owner's word. The superbot thread is updated.
- This is an extra fleet-manager PR because the ask came after fm #1064 had landed.

## Addendum 3 (same session, after fm #1065)

The owner asked for a continuation prompt. The next session reviews the live bot, adds a swear jar, and
extends uwulock to a whole-server lock and other speech styles (pirate, gangster).
- Written with `continuation-prompt` + `prompt-preflight` at superbot `86b44aa` (open PRs: 13, all
  dependabot) and fm `a64f0f6`.
- `docs/prompts/2026-12-21-superbot-review-swearjar-uwulock-styles-continuation.md`.
- It carries the greed research that lived only in chat; the design notes in it are labelled inference.
- This is an extra fleet-manager PR because the ask came after fm #1065 had landed.
