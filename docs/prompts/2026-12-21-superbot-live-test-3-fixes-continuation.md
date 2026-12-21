# Continuation prompt — SuperBot: fix ChatGPT's third live-test findings

> **Status:** `reference` · paste-ready, `continuation-prompt` skill shape. Preflight run
> 2026-12-21 at superbot `a610346` (sb #2500 live: Railway deploy `6d57d986` SUCCESS, the newest
> deploy at write time) and fm `27f2d0d`. Written by the session that built giveaways and the
> swear-jar masks (sb #2499, #2500), at the owner's ask. The owner pastes ChatGPT's interim
> report next to this prompt; the report is the input, and this prompt does not copy it.

---

```text
CONTINUE: SuperBot (menno420/superbot). Fix the findings from ChatGPT's third live test of
the bot (its interim report is in the owner's message next to this prompt). Do the P1s first,
in three batches that follow the report's "recommended next three fixes".

BEFORE YOUR FIRST TOOL CALL — state the task back, inline in this same reply, in four labelled
lines (never one fused paragraph, never a question):
  HE SAID — the ask in your own words, one or two sentences.
  ALREADY SETTLED — what the repo already decided about it, naming the file, or "nothing found yet".
  I INFER — the specs, constraints and scope the ask implies, and the follow-on the owner probably
            wants but did not spell out. Labelled inference.
  LEAST SURE — the one reading you are least sure of; he corrects it in a word.
Then begin.

WHERE THINGS STAND (verified 2026-12-21; re-check at HEAD before relying on any of it)
- superbot main = a610346 (sb #2500). Railway's newest deploy, 6d57d986, is SUCCESS on a610346,
  so the ChatGPT test ran against exactly what is live (the report says it could not establish
  the deployed commit; it is a610346). Open PRs: all dependabot.
- Live today: sb #2495-#2500 (routing fix, swear jar, uwulock styles + server lock, giveaways,
  masked swears). Each deploy was read healthy: 61 cogs, 1 login, 0 errors.
- The owner queue entry OQ-SUPERBOT-LIVE-PICKS (fm docs/owner-queue.md) holds the owner's open
  calls; (B) and (E) below come from it.

PRE-TRIAGE (code read by the previous session at a610346; confirm each before fixing)
P1 — privacy and permission integrity (batch 1)
- Ticket transcript audience. The !settings binding path warns when a log/transcript slot points
  at a channel @everyone can read (views/settings/edit_binding.py `_public_log_warning`, using
  utils/channel_privacy.py `is_log_destination` + `public_log_warning`). The ticket config panel's
  own transcript picker (views/tickets/config_panel.py, the transcript-log select near line 106)
  never calls it. That is the path the tester used.
- Proof-channel overwrites. The prize lock (cogs/proof_channel_cog.py lock/unlock, also used by
  giveaway grants) replaces #proof's permission overwrites wholesale: a synced channel comes back
  unsynced, with an extra SuperBot overwrite, and staff-role overwrites are wiped. This was
  disclosed in sb #2499 and filed as OQ-SUPERBOT-LIVE-PICKS (E).
P1 — runtime control (batch 2)
- Uwulock off switch. cogs/uwulock/stage.py `process` never reads the policy, and
  message_pipeline.py has no per-subsystem gate. Turning uwulock off only blocks NEW locks
  (services/uwulock_service.py `_lock` raises UwulockDisabledError), so an active lock very likely
  keeps rewriting while "off". This is REASONED from the code; the tester saw only the lock still
  listed, and member rewriting was not observed.
P2 — runtime control (batch 2)
- "Ayy, 420. Stay leafy." on the swear-jar reset. cogs/four_twenty_cog.py `_TRIGGER_RE` is
  `(?<!\d)4[:\-\s]?20(?!\d)`: it only excludes a digit on the left, so "menno420" matches, and
  the stage doesn't skip bot commands. The uwulock stage uses `is_bot_command` for exactly this.
- Disabling giveaways leaves running ones running (by design). Say so in the disable readback,
  e.g. "2 giveaways are still running; /giveaway cancel to stop them".
P2 — configuration consistency (batch 3; root causes not yet traced)
- Time roles: Diagnostics counts 2, the Time-Based Roles panel shows 3, including "Ocean" at
  0 days, which SuperBot then auto-assigned to the owner. Also: the panel doesn't explain how XP
  and time requirements combine. Start in views/roles/ (xp_roles_panel.py, main_panel.py) and the
  diagnostics source.
- Word Chain: deleting a chain leaves it on the management panel (cogs/chain_cog.py; creation
  already refreshes, deletion doesn't).
- Setup wizard: proposes new logging channels and no transcript destination when both already
  exist. Preload the existing bindings.
- Recent-message picker: embed-only messages show as bare IDs; label them by embed title.

DECIDED (do not re-litigate)
- Proof-channel fix = snapshot the channel's exact prior permission state when access is granted
  (its overwrites and whether it was synced to its category), persist it, and restore exactly
  that on expiry / -prize / giveaway expiry. The owner passed on the report that recommends
  this ("preserve proof-channel overwrites and restore the exact previous permission state"),
  and that closes OQ-SUPERBOT-LIVE-PICKS (E). Persist it, because timed access survives restarts.
- Live-bot rules: merging anything under superbot disbot/ restarts the LIVE bot. One focused PR
  per batch, each with regression tests. After each merge, read the Railway deploy (SUCCESS +
  boot log: cogs loaded, a login, no tracebacks, migrations) before the next disbot merge. If you
  can't check, say so and don't stack merges. If a deploy looks broken, revert first.
- Don't break: the prohibited-word filter, tickets, XP, reaction roles, polls, reminders, economy,
  blackjack, RPS, fishing, mining, BTD6, Limbus menus, uwulock (v1 member locks, styles, server
  lock), the swear jar, giveaways.
- New behaviour stays OFF by default per server where it is a feature; fixes are not features.
- Any feature that quotes or counts member text in a public post needs a channel-audience check.
- Codex: ask explicitly with "@codex review"; hard cap 3 rounds per PR. The owner: "If it's not
  super important don't request another round". superbot's codex-final-review skips PRs labelled
  do-not-automerge: apply the label before pushing the flip, remove it to merge.
- Leave !rpssettings, `channel` and thread slots out of Settings.

REJECTED, AND WHY
- Silently restoring only @everyone / the winner overwrite on #proof: that is what broke; restore
  the whole prior state.
- Treating "deleted messages reproduced in the activity log" as a bug to fix now: it is
  OQ-SUPERBOT-LIVE-PICKS (B), still the owner's call (relabel "Removed by automod: <reason>", or
  leave automod deletes out). Ask once in your first report; don't decide it.
- Image moderation: left off at the owner's request; its 403 is his to fix on platform.openai.com.

OPEN
- What "uwulock off" should do to active locks: end them (audited, their recaps posted) or pause
  them (kept, listed as paused, no rewriting)? Inference: end them, since the tester expected the
  lock gone. Ask the owner once and keep building the stage gate, which both answers need.
- Ticket transcript to a public channel: a warning like logging's, or refuse until confirmed?
  Inference: a warning plus a confirm button, because transcripts hold the whole private ticket.
- Ordinary-member behaviour and restart recovery were BLOCKED in the test: only the owner account
  and SuperBot were in the servers. Adding a second, non-staff account to a test server is the
  owner's step. Say so in your report; restart recovery can be shown with the verify-bot skill.
- After the fixes, the owner will probably want a ChatGPT re-test prompt like
  fm docs/prompts/2026-12-22-superbot-retest-chatgpt.md, aimed at these findings. Offer it.

READ FIRST (a floor, not a boundary)
- fleet-manager docs/repos/superbot/README.md, the "state review, swear jar, uwulock v2,
  giveaways" thread (verified at fm 27f2d0d), and OQ-SUPERBOT-LIVE-PICKS in docs/owner-queue.md.
- superbot docs/subsystems/giveaways.md and docs/subsystems/uwulock.md: the folios' binding rules.
- superbot's own .claude/CLAUDE.md (READ-ONLY) and its skills: verify-bot, pre-pr, session-close.
- The pre-triage paths above, verified at a610346.

YOUR FIRST STEP
Confirm the uwulock P1 with a test before touching it: a unit test that runs the uwulock stage
with an active lock while the policy reads enabled=False, and asserts it does not relay. Expect
it to fail today. Then report the triage to the owner (P1s confirmed or not; the questions
in OPEN; (B)) and start batch 1.
Railway: GraphQL at https://backboard.railway.com/graphql/v2. The proxy injects the credential;
send "Authorization: Bearer dummy" and a curl-like User-Agent from urllib. RAILWAY_PROJECT_ID /
RAILWAY_SERVICE_ID / RAILWAY_ENVIRONMENT_ID are in the env. Use deployments(first:5, input:{...})
matched on meta.commitHash, then deploymentLogs(deploymentId:..., limit:5000). Group the warnings.
Never print variable values, and never run `railway ... apply`.

DONE WHEN
- Batch 1 (tickets warning + proof-channel restore), batch 2 (uwulock off, 420 egg, giveaways
  disable readback) and batch 3 (time roles, Word Chain, setup wizard, picker labels) are each
  merged with tests, and each deploy has been read healthy before the next merge.
  If time runs short, batch 3 yields; the P1s don't.
- Gates per superbot PR:
    python3.10 scripts/check_quality.py --full
    python3.10 scripts/check_architecture.py --mode strict
  plus the generated artifacts when CI says stale (scripts/export_dashboard_data.py: keep
  site.json, data.js, dashboard.json; revert console.json). Local Postgres for the DB tests:
  `service postgresql start`, DATABASE_URL=postgresql://superbot:superbot@localhost:5432/superbot.
- The fleet-manager superbot thread and OQ-SUPERBOT-LIVE-PICKS are updated in one fm PR
  (`python3 bootstrap.py check --strict`, exit 0).

OUT OF SCOPE
- superbot's .claude/CLAUDE.md, Railway service config, the OpenAI key, global admin features,
  other servers. Don't `ruff format` tests/. No refactors beyond what a fix needs.
- New features (AFK, birthdays, autoresponders, snipe), music, VoiceMaster, social alerts,
  anti-nuke: not without the owner's pick.

LESSONS FROM THIS SESSION
- superbot CI's check_session_gate holds the merge until the PR appends a line for its session
  card to telemetry/model-usage.jsonl. The local full gate doesn't check this. Add the line with
  the card, or the flip goes red.
- Codex's four findings on giveaways were all races and partial writes (draw not atomic, rerolls
  unserialized, entries after the cutoff). Stateful features fail there: test the concurrent path
  against real Postgres.
- A defect disclosed but left unfixed (the #proof overwrites) came straight back as a P1 in the
  next live test. When a disclosed item touches privacy or permissions, ask the owner then,
  rather than leaving it for the queue.

CLOSE WITH
superbot: its session-close skill (born-red card in .sessions/ first, a telemetry line, flip
complete last). fleet-manager: the superbot thread, the owner-queue entry and a card; restart the
fm branch from origin/main after each squash-merge. Drive every PR you open to a terminal state,
and poll check-runs inside the turn (nothing wakes you on green).
```
