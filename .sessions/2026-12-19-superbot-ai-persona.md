# 2026-12-19 — superbot AI persona: playful and length-matched (record only)

> **Status:** `complete`

- **📊 Model:** opus-5 · medium · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXWnzwnncc55b8FKEmy](https://claude.ai/code/session_01QRypXWnzwnncc55b8FKEmy) · "Friendlier AI tone in fleet-manager/superbot"

💡 Session idea: make the bot's tone a per-channel AI profile setting, so a help
channel can stay terse while #general gets the playful persona.

## Previous-session review

The last superbot thread (sb #2476, prohibited-word filter v2) touched the cleanup
cog, not the AI prompt stack.

## Mission

Owner, live: loosen the bot's AI guardrails and make it chat in a friendlier, funnier
way — shorter, conversation-matched replies, play along with jokes, obey innocent
prank requests — while keeping guardrails against abuse.

## What happened

The work is in superbot (sb #2477 — details in that repo's
`.sessions/2026-12-19-friendlier-ai-persona.md`). This repo gets one thread entry in
`docs/repos/superbot/README.md`. Also fixed the Default environment's setup script,
which aborted when superbot was not in the session.

## Outcome

sb #2477 merged (`9241843`) after a clean Codex pass and green CI; GitHub deployment
status for production is `success`. Docs-only here; no Codex round for this record
PR ([D-0019]).
