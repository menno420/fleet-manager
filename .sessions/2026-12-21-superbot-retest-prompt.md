# 2026-12-21 — superbot: ChatGPT re-test prompt (record only)

> **Status:** `in-progress`

- **📊 Model:** opus-5 · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXZbCchTkRD6TwHVYxM](https://claude.ai/code/session_01QRypXZbCchTkRD6TwHVYxM) · "SuperBot ChatGPT test issues"

## Mission

Owner, live: a prompt for ChatGPT to review the bot in the test server again (a new server if
better), testing what is still uncertain. Focus: creating and managing roles must be easy, and
every setting must be easy to find.

💡 Session idea: let the bot itself post a "re-test checklist" embed after an update ships, built
from the merged PRs' "what should happen now" lines, so a tester and the owner work from the same
list.

## Previous-session review

The previous record (`2026-12-21-superbot-tickets-imagemod.md`) stands, with its post-merge
correction (fm #1060): the production OpenAI key is refused for moderation with a bare 403.

## What happened

Wrote `docs/prompts/2026-12-21-superbot-retest-chatgpt.md`. It recommends a fresh server, plus five
minutes in the old one for the public-log warning. The open items come from the sb #2482–#2488
thread entries. The role commands were read from superbot `disbot/cogs/role_cog.py` and
`role_grants_cog.py` at `d9cede7`. Linked from the prompts README and the superbot thread.

## Outcome

Prompt committed and linked. Docs-only, so no Codex round ([D-0019]).
