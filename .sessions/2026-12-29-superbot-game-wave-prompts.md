# 2026-12-29 — SuperBot game wave: four session prompts

> **Status:** `complete`

- **📊 Model:** claude · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXWxgcBYNGxy8UieXbM](https://claude.ai/code/session_01QRypXWxgcBYNGxy8UieXbM) · "Sonnet vs Opus model comparison"

💡 Session idea: a held release wave has no single record. One table of held PRs, their session number and
their file sets, written by whoever holds them, would replace reading thirteen PR bodies to find free ground.

## Previous-session review

The 28 December route fix (#1084) worked as written here: the start hook sent a product question to the
product entry instead of the full estate read.

## Scope

Owner, live, 2026-12-29: review this repo and superbot, find what is running (nine ChatGPT sessions),
and write four prompts for working sessions, one of them a multi-agent run, on the bot's game and RPG
feel and the AI Dungeon Master.

## Closeout

- Added `docs/prompts/2026-12-29-superbot-sonnet-game-wave.md` (four prompts and the comparison), its line in
  `docs/prompts/README.md`, and a thread in `docs/repos/superbot/README.md`.
- Read at superbot `1057a8a`: PR bodies and file lists of #2807–#2819, file lists of #2740, #2760, #2770, the
  adventure and characters plans, both ultracode docs. Nothing was run or changed in superbot.
- Not verified: whether a new session can use multi-agent mode (this one reports it as unavailable), and
  nothing about the games was tried in Discord.
- ⚑ The prompts put every Sonnet fan-out agent on Sonnet, against D-0040's Opus verifier tier, because the
  run tests Sonnet. They put a reward-free first quest ahead of NEXT-TASKS' three-player test.
