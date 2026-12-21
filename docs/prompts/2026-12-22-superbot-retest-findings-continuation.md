# Continuation prompt — SuperBot: fix the 2026-12-21 ChatGPT re-test findings

> **Status:** `reference` · paste-ready, `continuation-prompt` skill shape. Preflight run
> 2026-12-21 at superbot `d9cede7` (sb #2488 live, no open non-dependabot PRs) and fm `fccf338`.
> The owner attaches the report `SuperBot-Retest-2026-12-21.md` to the session. The ChatGPT chat
> was read with `tools/read_shared_chat.py`.

---

```text
CONTINUE: fix the findings from ChatGPT's 2026-12-21 SuperBot re-test (report attached by the
owner: SuperBot-Retest-2026-12-21.md; chat: https://chatgpt.com/share/6b28f7c8-0a24-83eb-81ac-12aed44ec5d0).
Roles first, then settings/logging, then the rest.

BEFORE YOUR FIRST TOOL CALL — state the task back, inline in this same reply, in four labelled
lines (never one fused paragraph, never a question):
  HE SAID — the ask in your own words, one or two sentences.
  ALREADY SETTLED — what the repo already decided about it, naming the file, or "nothing found yet".
  I INFER — the specs, constraints and scope the ask implies, and the follow-on the owner probably
            wants but did not spell out. Labelled inference.
  LEAST SURE — the one reading you are least sure of; he corrects it in a word.
Then begin.

WHERE THINGS STAND (verified 2026-12-21; re-check at HEAD)
- superbot main = d9cede7 (sb #2488). sb #2482–#2488 are merged and live, and each Railway deploy
  was read healthy (SUCCESS, 60 "Loaded cog" lines, logged in, no tracebacks). Only dependabot PRs
  are open.
- The re-test was run in a NEW server, "SuperBot Test 2026-12-21". 14 of its 15 re-checks passed;
  the logging fix is Partly. Owner only, no second account, so non-owner behaviour is unverified.
- Image moderation can't scan: production's OPENAI_API_KEY is the same key as the container's, and
  the moderation endpoint returns a bare 403 "Forbidden". The cause (key permissions or project
  settings) is INFERRED. Owner-only; no code change.
- fleet-manager records: docs/repos/superbot/README.md (top three threads = sb #2482–#2488).

READ FIRST (a floor, not a boundary)
- The attached report, whole. Its "Problems ranked by impact" table and Roles scorecard are the work list.
- docs/repos/superbot/README.md, the top three threads (verified at HEAD fccf338): what changed,
  what was left out on purpose, what is still open.
- superbot's own .claude/CLAUDE.md (READ-ONLY, never edit it) and its session-card convention.
- The 2026-12-21 superbot cards: .sessions/2026-12-21-settings-reach-all.md,
  -reaction-roles-entry.md, -tickets-imagemod-activation.md (snapshot of 2026-12-21).

OWNER'S WORDS (not written down elsewhere)
- "What I think is important mostly is that it will be very easy and intuitive to create and
  manage roles etc. It should also review the settings and how easily all settings can be found."
- ChatGPT's closing advice, which matches this: "prioritize role management and settings
  usability next … a new server owner still has to understand too much about how SuperBot works
  internally."

DECIDED (do not re-litigate)
- Live-bot rules: merging anything under superbot disbot/ restarts the LIVE bot. One focused PR
  per batch, each with regression tests. After each merge, read the Railway deploy (SUCCESS + boot
  log: cogs loaded, no tracebacks) before the next disbot merge. If you can't check, say so and
  don't stack merges. If a deploy looks broken, revert first, investigate after.
- Don't break: prohibited-word filter, ticket lifecycle/transcripts, XP/leaderboard, reaction
  roles, polls, reminders, economy, blackjack, RPS, fishing, mining, BTD6, Limbus menus.
- Image moderation's 403 is the owner's to fix on platform.openai.com; the bot's message already
  points there. Don't change code for it.
- Left out of sb #2486 on purpose, keep it so: `!rpssettings` (memory-only), `channel` (no
  settings), thread slots (command-only).

REJECTED, AND WHY
- Switching image moderation on for a server now → it would show "Active" and block nothing.
- Pinning AI to a provider to "fix" the label mismatch → sb #2483 made the stored default
  "inherit" on purpose. Fix the labels, not the routing.

WORK LIST — proposed batches; trace each in code before fixing (pointers verified at d9cede7)
B1 · Roles (owner priority)
  1. The server owner can't edit or delete new roles until they hold a higher role.
     views/roles/management_panel.py:67 `_editable_roles` → utils/role_feasibility.py:161
     `manageable_roles(actor=interaction.user)` filters by the actor's top role. The guild owner
     should be exempt from the actor check, but not from the bot's own hierarchy. Check the
     lifecycle service it mirrors too, and why Server Management says "6 of 8 manageable".
  2. Self-assign menus are buried (Reaction Roles → Role Menus → New Menu; limit under Advanced).
     Give Role Hub a top-level self-assign entry. `!rolemenu` should open the builder, not the hub.
     The hub description should name all role kinds.
  3. Temporary roles: no grant button in the hub (command only). An expiry appears to remove the
     same role later re-granted by a self-pick menu (report #6, INFERRED by the tester; confirm in
     the expiry worker before fixing).
  4. Role Diagnostics shows "Time Thresholds 1" next to "(no time-based roles configured)" (#7).
  5. Small: the hierarchy error has no fix step (say "move SuperBot's role above it in Server
     Settings → Roles"); `!help assignroles` says "No command…found" because the command is
     `hidden=True` (cogs/role_cog.py:442), though the last prompt listed it, so unhide it or
     drop it from owner-facing lists; the delete confirmation keeps its buttons after success; the reaction-role picker
     offers the command message itself; the context menu said "Target message id specified is
     invalid" on a just-sent message (cause unknown).
B2 · Settings and logging
  6. A public log destination saves from Settings with no warning; the warning appears only
     under Open Panel / `!logging` (#2). Warn at save time and on the Settings page. The old
     server's diagnostics ("Needs setup", "Missing bindings") also stay clean while both logs are
     public.
  7. Jargon still shown to owners (report § 2): "Per-guild", "S7", "per_category", "unbound",
     `counters.total_channel (current='')`, raw setting paths, True/False, "guild", "cog
     routing", "mutation", "scope", "process-local"; the AI page says "Read-only" and shows
     `core/runtime/ai/`; diagnostics say "KV value", "coercion", "Resolver", "kind-drift",
     "(planned)".
  8. Findability: Starboard has no named group (it's under Community); prohibited words are under
     Cleanup; the old server shows "Cleanup channel" #mod-log while Settings says "not set".
B3 · AI
  9. Provider labels disagree: Settings "deterministic (default)", `!ai status` "Bot default
     provider openai", readiness "anthropic", last used "anthropic" (cogs/ai_cog.py:194). Show one
     effective provider and where it comes from.
  10. Possible regression: "@SuperBot how do you get a degree 100 paragon?" now replies "I drafted
     an answer, but it included game details I can't verify, so I held it back". On 20 Dec it
     answered. `!btd6 ask` still works. The text is in core/runtime/ai/natural_language_stage.py.
B4 · Small
  11. `!counting` in the counting channel is logged as an invalid game move (#4).
  12. Word Chain asks for the "Allowed word" before explaining the rule (#10).
  13. Setup: the Staff role created in step 3 must be picked again in step 7. Opening Advanced
     alone shows `in_progress` / step `depth`; say "editor open" (#9).

OPEN (ask the owner, keep working meanwhile)
- Report #4: SuperBot's moderation deletes (caps, prohibited word) appear with their text under
  "Message deleted" in the staff-only log. sb #2482 hid only the bot's own command-cleanup
  deletes. Lean: keep the text, since staff need evidence and the log is private, but label it
  "Removed by automod: <reason>" instead of a generic delete. Ask him which he wants.
- Whether to migrate ai_guild_policy rows already pinned to "deterministic" (open since sb #2483).

YOUR FIRST STEP
Attach superbot (add_repo, access push), clone it, and confirm main is still d9cede7 or read what
moved. Then reproduce B1.1 in a unit test against `manageable_roles` with a guild-owner actor
whose top role is @everyone. It should fail before the fix.

DONE WHEN
Each batch is merged with regression tests, its deploy read healthy, and B1 + B2 landed at
minimum. Run superbot's gates before each push: quality check, mypy, architecture strict, full
pytest (the commands are in its docs/CLAUDE.md; check them, don't guess). Then a fleet-manager
record PR: a new thread at the top of docs/repos/superbot/README.md, plus a session card, with
`python3 bootstrap.py check --strict` exit 0. Offer the owner a ChatGPT re-test prompt for what
changed (the last one: docs/prompts/2026-12-21-superbot-retest-chatgpt.md).

OUT OF SCOPE
- superbot's .claude/CLAUDE.md (read-only), Railway service config, the OpenAI key, global admin
  features, other servers. Don't `ruff format` tests/. No refactors beyond what a finding needs.

LESSONS FROM THIS SESSION
- I wrote "production's key is a separate value" without checking; it was the same key. Measure
  production config before writing about it.
- superbot's codex-final-review workflow posts `@codex review` when the card flips, and that
  counts against the 3-round cap. Earlier cards undercounted rounds.
- fleet-manager squash-merges: restart the branch from origin/main after each merge, or the next
  PR conflicts with the squashed copy. Push plainly after a merge deleted the remote branch
  (--force-with-lease fails as "stale info").

CLOSE WITH
superbot: the session card flipped to complete as the LAST commit, after the Codex verdict on that
head; telemetry/model-usage.jsonl row (CI's check_session_gate needs both). fleet-manager: the
session-close skill. Every PR you open driven to merged or explicitly handed off.
```
