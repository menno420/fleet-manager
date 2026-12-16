# 2026-12-16 — superbot BTD6 data refresh to v58.1 (record only)

> **Status:** `complete`

- **📊 Model:** opus-5 · medium · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXV7U9XZcG5PnQZsa9j](https://claude.ai/code/session_01QRypXV7U9XZcG5PnQZsa9j) · "Fleet manager and superbot data update"

💡 Session idea: superbot's dispatch-only `btd6-data-refresh.yml` runs `--overlay`
alone, which cannot add a new tower or paragon; v58 brought both. A refresh that
only overlays reports "done" while the roster stays a version behind.

## Previous-session review

The last hub commit (#1049) was another adversarial pass over the final EAP mail,
unrelated to superbot. The superbot Layer-2 entry was last trued 2026-09-04 (the
rebuild review) and still described the repo as untouched since sb #2450 — true
until this session: superbot `main` was still at `5e3a667b` when cloned today.

## Mission

Owner, live: review fleet-manager and superbot, update the bot's BTD6 data to the
latest BTD Mod Helper export, and make sure the AI answers correctly from it.

## What happened

The work is in superbot (sb #2470 — details in that repo's
`.sessions/2026-12-16-btd6-data-v58-1.md`). This repo gets one thread entry in
`docs/repos/superbot/README.md` so the next session finds it.

## Outcome

sb #2470 merged (`28f54a3e`) after a clean Codex pass on its pre-flip head and green CI;
the production deploy succeeded and its boot log shows the Postgres store auto-seeded
77 blobs to 58.1. Docs-only here; no Codex round requested for this record PR ([D-0019]).
