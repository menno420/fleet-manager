# 2026-12-21 — superbot: continuation prompt for the re-test findings (record only)

> **Status:** `in-progress`

- **📊 Model:** opus-5 · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXZbCchTkRD6TwHVYxM](https://claude.ai/code/session_01QRypXZbCchTkRD6TwHVYxM) · "SuperBot ChatGPT test issues"

## Mission

Owner, live: a continuation prompt for the next session to review and work on the findings of
ChatGPT's 2026-12-21 re-test. The owner supplied the report and the chat link.

💡 Session idea: commit ChatGPT test reports (with server and message links stripped) under
superbot `docs/qa/`, so the next fix session reads the report from the tree instead of an upload.

## Previous-session review

`2026-12-21-superbot-retest-prompt.md` stands. The re-test it set up ran and confirmed 14 of 15
fixes; its roles and settings sections produced the findings this prompt hands over.

## What happened

Read the report and the shared chat (`tools/read_shared_chat.py`, after `pip install playwright`).
The chat adds a possible BTD6 mention regression the report lists only in its command record.
Traced the top role finding to `utils/role_feasibility.py` `manageable_roles` (actor top-role
filter, no guild-owner exemption). Found that `!assignroles` is `hidden=True`, which explains the
help miss. Wrote `docs/prompts/2026-12-22-superbot-retest-findings-continuation.md`, linked from
the prompts README and the superbot thread.

## Outcome

Prompt committed and linked. Docs-only, so no Codex round ([D-0019]).
