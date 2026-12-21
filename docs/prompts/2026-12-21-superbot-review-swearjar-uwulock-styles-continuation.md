# Continuation prompt — SuperBot: state review, swear jar, uwulock v2 (server lock + speech styles)

> **Status:** `reference` · paste-ready, `continuation-prompt` skill shape. Preflight run
> 2026-12-21 at superbot `86b44aa` (sb #2494 live; open PRs: 13, all dependabot) and fm `a64f0f6`.
> Written by the session that built uwulock (sb #2494), at the owner's ask.

---

```text
CONTINUE: SuperBot (menno420/superbot). Three things, in this order:
  (1) review the current state of the live bot;
  (2) add new features, starting with a swear jar;
  (3) uwulock v2: lock a whole server, and lock people to other speech styles (pirate, gangster, ...).

BEFORE YOUR FIRST TOOL CALL — state the task back, inline in this same reply, in four labelled
lines (never one fused paragraph, never a question):
  HE SAID — the ask in your own words, one or two sentences.
  ALREADY SETTLED — what the repo already decided about it, naming the file, or "nothing found yet".
  I INFER — the specs, constraints and scope the ask implies, and the follow-on the owner probably
            wants but did not spell out. Labelled inference.
  LEAST SURE — the one reading you are least sure of; he corrects it in a word.
Then begin.

OWNER'S WORDS (2026-12-21, live; not written down elsewhere)
  "review the current state of the bot and also see if we can add some different features like
  the swear jar, and to update the uwu lock so that it can lock a whole server and also lock
  people to different kinds of things, like for example make people talk like pirates or gangsters"
  Earlier the same day, mid-build: "If it's not super important don't request another round"
  (about Codex review rounds).

WHERE THINGS STAND (verified 2026-12-21; re-check at HEAD before relying on any of it)
- superbot main = 86b44aa (merge of sb #2494, uwulock). Railway deploy 12a5a220: SUCCESS, 61 cogs
  loaded, 1 login, 0 error lines, "Applied migration 105: uwulock locks", slash sync added
  /uwulock add|list|remove + the "Uwulock" member menu. Open PRs: 13, all dependabot.
- Uwulock is OFF by default and has NOT been tried in a real server yet (the completion cert
  docs/planning/feature-completion/units/uwulock.md has the live walkthrough pending). The owner
  turns it on in !settings -> Uwulock.
- Earlier today: sb #2489-#2492 (ChatGPT re-test fixes) and sb #2493 (level-ups posted once) are
  merged and their deploys were read healthy.
- Two owner questions are still open (superbot thread "Open, owner's call"): relabel automod
  deletes in the activity log, or drop them? Migrate ai_guild_policy rows pinned to
  "deterministic"? Don't decide them for him; mention them once in your first report.
- A ChatGPT re-check of sb #2489-#2492 has a paste-ready prompt (fm
  docs/prompts/2026-12-22-superbot-retest-chatgpt.md). Whether it has been run is unknown. If the
  owner attaches its report, it is input to item (1).

READ FIRST (a floor, not a boundary)
- fleet-manager docs/repos/superbot/README.md, the sb #2489-#2494 threads (verified at fm a64f0f6).
- superbot docs/subsystems/uwulock.md: the uwulock folio. Its "Rules & invariants (binding)" list is what v2
  must keep. Then the code:
    disbot/utils/uwuify.py            pure rewrite; protected spans; crc32-seeded RNG; >2000 chars -> original, score 0
    disbot/services/uwulock_service.py lock/unlock/record_relay; per-guild asyncio.Lock admission
    disbot/cogs/uwulock/{stage,relay,schemas}.py  pipeline stage order 45; webhook relay; settings
    disbot/cogs/uwulock_cog.py        commands, recap, expiry timers, boot reconcile
    disbot/migrations/105_uwulock_locks.sql
- superbot disbot/core/runtime/message_pipeline.py: the stage-order table, which is the single source of truth.
  Cleanup (prohibited words) is order 10 and deletes; XP 30; uwulock 45.
- superbot disbot/cogs/cleanup/word_filter.py + disbot/utils/text_obfuscation.py: the existing
  word matcher (leetspeak and look-alike letters). A swear jar should reuse it, not fork it.
- superbot's own .claude/CLAUDE.md (READ-ONLY) and its skills: new-subsystem (wraps
  scripts/new_subsystem.py check; use it for the swear jar), verify-bot (boots the separate TEST
  bot against local Postgres; always allowed, can't touch the live bot), pre-pr, session-close.

FROM THIS CHAT: the "greed" research (only a one-line mention is committed)
- greed.best and top.gg return 403 to the fetcher, so the research used BotBoard, discordbotlist,
  search excerpts, Sigil's docs (getsigil.me/docs/uwu-lock) and github.com/astlyx/uwulock-eng.
- greed's uwulock extras that superbot did NOT build, from search excerpts only, never opened:
  - a "roulette" mode: each message has a 0.5-20% chance of being rewritten (default 5%), capped at
    1-120 rewrites an hour (default 30);
  - five intensity levels.
  They are candidates for v2, not requirements.
- The swear counter in the owner's screenshot is a separate bot ("SwearJar", top.gg 1440752408882974840),
  not greed. What exactly it does is unknown: its page 403s. Design from the owner's intent, and say
  what you assumed.
- Features greed has that superbot lacked as of 2026-12-21 (a grep of disbot/ then; confirm):
  - small: snipe (show deleted messages), AFK;
  - medium: giveaways, autoresponders, birthdays, confessions;
  - each its own project: VoiceMaster, music (no voice code at all), social alerts, anti-nuke, image/meme commands.
  "Different features like the swear jar" is plural: propose a short ranked list to the owner
  after the swear jar, and build only what he picks.

DECIDED (do not re-litigate)
- Live-bot rules: merging anything under superbot disbot/ restarts the LIVE bot. One focused PR
  per feature, each with regression tests. After each merge, read the Railway deploy (SUCCESS +
  boot log: cogs loaded, a login, no tracebacks) before the next disbot merge. If you can't check,
  say so and don't stack merges. If a deploy looks broken, revert first, investigate after.
- Don't break: prohibited-word filter, ticket lifecycle/transcripts, XP/leaderboard, reaction
  roles, polls, reminders, economy, blackjack, RPS, fishing, mining, BTD6, Limbus menus, and now
  uwulock v1 (single-member locks keep working exactly as they do).
- New features ship OFF by default per server, configurable in !settings (the uwulock pattern:
  SubsystemSchema + settings_keys + a service-side policy loader).
- Uwulock relay design stays: send the rewrite through a per-channel webhook first, then delete the original;
  AllowedMentions.none() on reposts; recaps use AllowedMentions(everyone=False, roles=False,
  users=[member]); only lines from the lock's own channel may be quoted in a recap (that was the
  Codex P1 on sb #2494); unlock deletes the row before forgetting the cache.
- Codex: ask explicitly with "@codex review"; hard cap 3 rounds per PR. By the owner's word, don't request
  a further round unless it is super important. superbot's codex-final-review skips PRs labelled
  do-not-automerge: apply the label before pushing the flip, remove it to merge.
- Image moderation's 403 is the owner's to fix on platform.openai.com. Don't change code for it.
- Left out on purpose, keep it so: !rpssettings (memory-only), `channel` (no settings), thread
  slots (command-only).

REJECTED, AND WHY
- Switching image moderation on for a server: the owner's call, not a session's.
- Pinning AI to a provider to fix the labels: rejected for sb #2491; the labels were fixed at the source.
- Quoting any line in a recap regardless of channel: it leaked private-channel text (Codex P1).

DESIGN NOTES (this session's inference, not owner decisions: confirm or override)
- Styles: give the lock a `style` (uwu default, plus pirate and gangster), stored on the lock row
  (new migration 106; v1 rows read as uwu). Keep one pure rewriter per style next to
  utils/uwuify.py, sharing its protected-span handling and its 2000-char rule. Keep the
  uwulock name and commands, and add a `style` option to /uwulock add and the member menu.
- "Gangster": write the movie-mobster register ("see", "capisce", "the boss"). Don't caricature
  a real dialect or ethnic speech. Pirate speech is the easy, safe one; ship it first.
- Server-wide lock: a guild-level lock (e.g. /uwulock server [minutes] [style]) that rewrites
  every non-exempt member. Open points to settle:
  - exempt staff and bots;
  - how it interacts with uwulock_max_locked;
  - which wins when a member has both a personal lock and the server lock;
  - one recap per server rather than per member.
  The real risk is Discord rate limits: a busy server means one webhook send plus one delete per
  message. Measure and degrade (leave messages as written) rather than assume a number, and test
  the burst path.
- Swear jar: count matched words per member and server (a leaderboard / "jar" total); optionally
  a fine in the economy, which is the owner's call. The fork is which words count:
  - the prohibited list, which cleanup at stage 10 already deletes, so it would count there;
  - or a separate, allowed "jar" list that only counts.
  Ask him, and keep building the counter and storage while you wait.

OPEN (the owner's call)
- Which words the swear jar counts, and whether it fines coins.
- Which further features to build after the swear jar (your ranked list).
- The two open questions above (automod relabel; ai_guild_policy migration).

YOUR FIRST STEP
Review the state, which is the owner's item (1):
- read superbot origin/main and its newest Railway deploy;
- grep the last 24 h of production logs for Traceback/ERROR;
- list open non-dependabot PRs;
- skim docs/planning/feature-completion/README.md for units with live walkthroughs pending.
Report it in plain words, then start the swear jar.
Railway: GraphQL at https://backboard.railway.com/graphql/v2. In cloud sessions the proxy injects
the credential (send "Authorization: Bearer dummy"); RAILWAY_PROJECT_ID / RAILWAY_SERVICE_ID /
RAILWAY_ENVIRONMENT_ID are in the env. Use `deployments(first:5, input:{projectId,serviceId,environmentId})`,
match meta.commitHash, then `deploymentLogs(deploymentId:..., limit:2000)`.
Never print variable values, and never run `railway ... apply`.

DONE WHEN
- The state review has been reported to the owner.
- The swear jar is merged with tests. Run scripts/new_subsystem.py --key <key> ... check
  (it covers registry, hub, help hook, docs rows, INITIAL_EXTENSIONS, extension_roles.yaml and the folio).
- Uwulock v2 (styles, then the server lock) is merged with tests: one PR each, or one if small.
- Each merge has its deploy read healthy.
Gates per superbot PR:
  python3.10 scripts/check_quality.py --full
  python3.10 scripts/check_architecture.py --mode strict
plus the generated-artifact refreshers that fail CI when stale:
  - scripts/export_dashboard_data.py (keep site.json, data.js and dashboard.json; revert console.json);
  - scripts/extension_crosswalk.py --write;
  - scripts/scan_env_usage.py --write-doc;
  - scripts/completion_scoreboard.py --write;
  - scripts/check_completion_ledger_parity.py --strict.
Then the fleet-manager superbot thread is updated in one fm PR (`python3 bootstrap.py check --strict`, exit 0).

OUT OF SCOPE
- superbot's .claude/CLAUDE.md (read-only), Railway service config, the OpenAI key, global admin features,
  other servers. Don't `ruff format` tests/. No refactors beyond what a feature needs.
- Music, VoiceMaster, social alerts and anti-nuke: not without the owner's pick.

LESSONS FROM THIS SESSION
- Codex's best finding on sb #2494 was a privacy leak across channels (P1), not a crash. Any
  feature that quotes or counts member text in a public post needs a channel-audience check.
- A new subsystem trips about a dozen pins (community-hub buttons, hub registry, slash-surface
  ledger, test isolation, env-vars doc, completion parity, generated artifacts). Run the full gate
  before the first push, not after CI.
- The free-key Gemini check returned 503 three times. Don't plan verification around it.

CLOSE WITH
superbot: its session-close skill (born-red card in .sessions/ plus a claim at the start; flip
complete last; telemetry row; claim deleted). fleet-manager: the superbot thread and a card;
restart the fm branch from origin/main after each squash-merge. Drive every PR you open to a
terminal state, and poll check-runs inside the turn (nothing wakes you on green).
```
