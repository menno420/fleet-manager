# 2027-01-02 — SuperBot: `!` command menus visible again

> **Status:** `complete`

- **📊 Model:** claude · medium · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXVN11D1BSEPsnv2iAS](https://claude.ai/code/session_01QRypXVN11D1BSEPsnv2iAS) · "SuperBot prefix command menus"

Owner, live: orient in both repositories; the "Open privately" button is ruining the bot, turn it off by default and
open every prefix command in the chat, visible to everyone, with hiding as a toggle.

## Closeout

- SuperBot: sb#3018 merged (`2d518199`); Railway reported SUCCESS for that commit, and the boot log shows a login and
  no match for error or traceback. Nothing was tried in Discord.
- Codex: three rounds. The first two found six real defects, fixed. The third answered on the head before the last
  fixes, which had a full test run and one Gemini pass only.
- Here: a thread in `docs/repos/superbot/README.md`.
- Capability delta: null
- Layer-2 handoff: docs/repos/superbot/README.md — menus in the channel

⚑ I asked for the third Codex round after a rejected push, so it reviewed the old head. Check the push before asking.

💡 Session idea: a SuperBot test that runs every prefix command with default settings and fails on a button-only reply.

## Previous-session review

The 1 January card named what was released and what was not, which made the starting state clear in one read.
