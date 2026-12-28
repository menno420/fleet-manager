# 2026-12-28 — SessionStart routing

> **Status:** `complete`

- **📊 Model:** gpt-6 · medium · runtime bugfix
- **📍 Venue:** chatgpt-work
- **🔗 Session:** unavailable — no Claude session link on this surface.

💡 Session idea: Exercise both a product question and a policy question through the emitted reminder after a routing change.

## Previous-session review

#1082 and #1083 aligned the written routes. The hook still requires the whole estate route on every start and sends work to a deferred replacement.

## Scope

Owner approved correcting the hook and merging after checks on 28 December. Apply D-0044 and OD-27 to cold and warm starts, test in isolation and align hook reference. GPT owns this change from 60f013da. No settings changes. Effort label follows the prior card convention, actual effort unknown.

## Closeout

- PR #1084. 706fe594 updated .claude/hooks/session_start.py, 58822ac9 added .claude/hooks/test_session_start.py and d2b58a65 aligned .claude/hooks/README.md. No registration changes.
- Verification in disposable trees with the eight path fixtures, twice. `python -B .claude/hooks/test_session_start.py -v` ended with `Ran 3 tests in 0.011s` and `OK`. Covered unknown sources, resume, compact, fork, missing files, alternate root and bad input. Verified each path separately on main. Fresh Claude delivery remains unobserved.
- GitHub Codex round 1 answered on d2b58a65fe1f379c4a730a5257af1f332f16ffeb with no findings. Read back all four files at that head. Only card metadata, badge and closeout follow under D-0019.
- Actions run 52191577395 reported `check: 2 finding(s):` for preflight and the added-card hold. Local strict gate unavailable on the connector route. Run 52191832620 rejected the task class. Corrected the card label to runtime bugfix and the unavailable link syntax against scripts/preflight.py. Check the final gate and main after completion.
- ⚑ Kept the estate file checks as diagnostics. No product, settings or installation changes. Next actor verifies the reminder on a real Claude start.
