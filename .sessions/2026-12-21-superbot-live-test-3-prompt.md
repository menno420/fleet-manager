# 2026-12-21 — superbot: continuation prompt for the third live-test fixes (record only)

> **Status:** `complete`

- **📊 Model:** opus-5 · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXUsnP57SPGnBFRq29v](https://claude.ai/code/session_01QRypXUsnP57SPGnBFRq29v) · "SuperBot review, swear jar, uwulock v2"

**Third records PR this session, stated reason:** the owner asked for this prompt after fm #1068
and #1069 had merged.

## Mission

Owner, live: *"use the continuation prompt skill to direct the next session. I asked chat gpt for
another live bot test and these were the results, use them for the prompt, I will share the same
message in the new session along with your prompt"*.

## What happened

- `docs/prompts/2026-12-21-superbot-live-test-3-fixes-continuation.md`: the prompt. Preflight at
  superbot `a610346`. Railway's newest deploy, `6d57d986`, is SUCCESS on `a610346`, so the test
  ran against exactly the live code.
- Pre-triage by reading the code:
  - **Uwulock off switch.** The stage `process` and the pipeline's `dispatch` loop were both
    opened; neither reads the setting.
  - **420 easter egg.** The trigger regex was run against `!swearjar reset menno420` and
    matched.
  - **Ticket config panel.** It doesn't call `public_log_warning`. The Settings binding path
    does.
- `docs/prompts/README.md` ledger entry; the superbot thread gains a "Next" pointer.

## Close-out

- Layer-2 handoff: docs/repos/superbot/README.md — thread "state review, swear jar, uwulock v2, giveaways" gains the hand-off pointer
- PR: this branch's fm PR.
- Capability delta: none new.
- ⚑ Inference written as DECIDED in the prompt: the owner passing on the report counts as his
  answer to OQ-SUPERBOT-LIVE-PICKS (E), restoring #proof's exact prior permissions. Flagged
  to him in the reply; the queue entry is left for the fixing session.
- ⟲ Previous-session review: fm #1068 and #1069 recorded sb #2499 and #2500 and named the
  #proof overwrite defect as an owner question (E). ChatGPT's live test then rated that same
  defect P1. A disclosed permission defect should be put to the owner on the spot, not left
  in the queue.
- 💡 Session idea: have the four_twenty, counting and chain stages share one "is this a bot
  command" guard with uwulock (`is_bot_command`). Each easter egg or game stage that reacts to
  message text has had to learn to skip commands on its own.
