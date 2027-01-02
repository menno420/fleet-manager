# superbot — the entry point

> **Status:** `living-ledger` · front page true as of **2026-12-22**; each thread below carries its own date
>
> **What this is:** fleet-manager's entry point for `menno420/superbot` —
> where the last session left off and where the next one should look.
> **Canonical for nothing.** The repo's own `docs/operations/` runbooks win
> on what runs where; the live tree wins over everything. This one page is the
> whole folder; depth files are created when a thread needs one.
>
> Certainty tags per
> [`../../findings/2026-08-05-foundation-continuation.md`](../../findings/2026-08-05-foundation-continuation.md).

## Product route · 2026-12-27

Start in [menno420/superbot](https://github.com/menno420/superbot/blob/main/README.md). Follow its agent orientation, current state and NEXT-TASKS. Check active PRs and recent cards there. Read the dated threads below only for background.

Railway service configuration checked on 27 December lists `menno420/superbot` as source for the live `superbot-production` worker, panel and site. Check each service's current watch paths and deployment separately using the [production guide](https://github.com/menno420/superbot/blob/main/docs/operations/production-deployment.md). A worker replacement interrupts the bot. Never stop, scale, disconnect, delete or reconfigure the worker or Postgres without the owner's explicit directive.

## Background · 2026-12-22

34 changes merged into `disbot/` from 16 to 22 December after none since 14 July.

- **A successor is planned, not started.** Its scope is the owner's to set:
  `OQ-SUPERBOT-SUCCESSOR-SCOPE` in [`owner-queue.md`](../../owner-queue.md). Until
  then this repo is where the bot gets better.
- **What is still his to pick:** `OQ-SUPERBOT-LIVE-PICKS`, same file.

*History:* from 2026-08-21 to 2026-12-22 this page called the repo **frozen**, a
behaviour reference for a clean game-community bot. That bot was built as
[`spider-bot`](../spider-bot/README.md) and is separate and live
([plan](../../planning/2026-08-21-game-community-bot/README.md));
[`superbot-next`](../superbot-next/README.md), the ground-up rebuild, is parked.
Work on this one resumed on 2026-12-16 at the owner's request. That it is
therefore no longer frozen is a session's reading of what he asked for, not a
sentence of his.

Facts a fresh session needs that the repo will not volunteer
(`MEASURED` 2026-08-21, fm #878 review, unless a line says otherwise):

- **Start at its root [`README.md`](https://github.com/menno420/superbot/blob/main/README.md)** (added 2026-12-22), which leads to
  `docs/AGENT_ORIENTATION.md`, the reading router, and `docs/current-state.md`.
  "The live tree wins" starts there.
- **The dependabot PRs are parked by doctrine** (13 open, `MEASURED` 2026-12-22) — D‑0017 explicitly
  exempts third-party automation (`../../decisions.md` § D‑0017); do not start
  dispositioning them as abandoned session work.
- **What holds a PR** (`MEASURED` 2026-12-21 from the event log of sb #2501 and #2502): the unfinished
  session card. The `do-not-automerge` label only stops auto-merge if it is on the PR when it opens,
  because `auto-merge-enabler.yml` runs on open, reopen and ready and reads the labels of that event.
  Put on seconds after opening it can go either way: on sb #2507 auto-merge never armed, and the green PR
  was merged by hand.
  It does stop the automatic Codex review, if it is on before the finished card is pushed.
- **Working contract:** required check on `main` is `Code Quality`; the kit
  gate (`python3 bootstrap.py check --strict`) runs **honestly red at 2**
  (orientation-budget, enforcement-unwired) — expected, never "fixed" by
  suppression; kit updates go vendor-dist + bump-pin, never `adopt`/`upgrade`
  (both over-correct here — program §7, 2026-08-13). And its own
  `docs/current-state.md` still records seat-era 403 walls (ref deletion,
  tag-push, raw api.github.com) that the estate has since refuted — in this
  one repo, "the tree wins" carries the caveat *except its recorded walls*,
  which are dated venue records, 11 of them deliberately allowlisted.

## Threads

### Thread: `!` command menus show in the channel again — **live**, 2027-01-02

Owner, live: *"any and all prefix commands should just open what they are supposed to open in the chat, visible to
everyone. If you want to hide your commands you can use slash commands"*, with hiding as a toggle, off by default.
[sb #3018](https://github.com/menno420/superbot/pull/3018) is merged (`2d518199`) and deployed. The toggle is
`help.private_menus`. The bot owner's cross-server reports keep the button. `!setup` and `/myprofile` were not changed.
**Keep this when adding a panel:** a `!` command posts publicly unless the server turned the toggle on. Not tried in Discord.

### Thread: adventure modes and a brainstorm — **live, and waiting for the owner**, 2027-01-01

`/adventuremode` (sb #3012 and #3013) chooses how rough AI stories and pictures may get, for the server or one channel, and lets the
owner change the AI limits. He is brainstorming about more, typed moves first:
[the ideas page](https://github.com/menno420/superbot/blob/main/docs/ideas/adventure-brainstorm-2027-01-01.md). Nothing on it is
approved. What to try in Discord is on [superbot#2838](https://github.com/menno420/superbot/issues/2838).

### Thread: the held work released — **sb #3008 and #3009**, 2027-01-01

Owner, live: *"Make sure everything thats not released get released now. And find out why they keep sitting unreleased"*.
Two releases carry the independent fixes, #3007, #2884 and the dependency updates whose checks passed. Not released:
the role stack (sb #3000), which stops removing the previous time tier although that is the default setting, the AI
drafts from before sb #2844, and four dependency updates whose checks fail. Reasons per PR:
[superbot card](https://github.com/menno420/superbot/blob/main/.sessions/2027-01-01-release-remaining.md).

**Why it piled up** *(corrected the same day; this first said that GPT sessions never see the rule)*: they are pointed to his
rule to merge right after review (superbot Q-0292), but at least two handoff prompts of 30 December pass a hold on beside it, and
auto-merge covers `claude/*` branches only. Details: superbot `.sessions/2027-01-01-release-held-work.md`.

### Thread: overnight verification lane beside GPT's role work — **mostly released**, 2027-01-01

Nine PRs. **1 January: sb #2967, #2969, #2975, #2976, #2977, #2979 and #2981 are live** (sb #3008, `2ab826f5`), not yet
tried in Discord. #2971 and #2973 are still open; #2973 is also missing from the role release #3000. Heads, integration order, the one conflict (#2973 with #2976) and the open probe findings are in
[sb #2838](https://github.com/menno420/superbot/issues/2838#issuecomment-8268483586). Owner choices:
`OQ-SUPERBOT-HELD-DRAFTS-2026-12-31`. A PR whose base is not `main` gets no CI by itself; run `code-quality.yml`
by `workflow_dispatch` on its branch.

### Thread: a held ChatGPT wave and a Sonnet game wave — **open**, 2026-12-29

Read on 29 December at superbot `1057a8a`: nine ChatGPT sessions (01–09) hold draft PRs sb #2807–#2819
for one coordinated release, and #2729, #2740, #2760 and #2770 are held too. None touches the adventure,
fight or explore code. Four Sonnet prompts for that free ground are in
[`prompts/2026-12-29-superbot-sonnet-game-wave.md`](../../prompts/2026-12-29-superbot-sonnet-game-wave.md);
their PRs are also to stay draft. Check the live PR list before relying on this.

### Thread: switches, private text, stored values; both repositories in order — **landed and live, sb #2504–#2507** (2026-12-22)

The [continuation prompt](../../prompts/2026-12-22-superbot-and-repo-order-continuation.md) carried out,
steps 1 to 5. Every pull request merged on green CI; the two that restart the bot were followed by a
read of the Railway deploy.

- **sb #2504 — the two bugs named below.** The prize panel's **Timed Access** button works, and a ticket
  transcript channel can be cleared again. Merge `86d1ded`; deploy `e35d79c7` SUCCESS.
- **sb #2505 — front doors** (docs only). A root `README.md` that says the bot is live and where things
  are.
- **sb #2506 — 93 finished plans to `docs/archive/planning/`** (docs only), folders that say what belongs
  in them. It also lets the session gate accept an old card in which only a link's folder changed.
- **sb #2507 — the bug classes as tests, and what they found.** Three tests ask the whole bot one
  question each:
  - *Does an "enabled" setting stop its feature?* **The AI switch only stopped chat replies**; setup
    suggestions and the BTD6 explanations ignored it. The gateway now checks it for every request.
  - *Can everyone read the channel this private text goes to?* **The starboard copied messages out of
    private channels** (tickets, staff) to the public board. It now posts only what every reader of the
    board could already see. The security alert channel warns like the log channels do.
  - *Does a form open on what is stored?* **Running setup again undid choices**: "Where can people use
    commands?" opened on "Anywhere", so saving it untouched lifted a server's channel limit. Six setup
    steps and fourteen pop-up forms now open on the stored values.
  - Codex round 1: one P2, in the paid quality runs only; fixed, no second round. Merge `9637357`;
    deploy `7b5ce995` SUCCESS, 61 cogs, one login, 0 errors, no migration.

**What members and admins may notice:** a server that never switched AI on gets the built-in setup
suggestions instead of AI-written ones; starred messages from a channel some board readers can't see are
no longer posted. Posts already on the board stay.

**Not checked:** none of the new screens was clicked through in Discord. What ordinary members can see
and do still needs a second, non-staff account in a test server.

**Next:** his pick in `OQ-SUPERBOT-LIVE-PICKS` (A). Without one: the front doors of the
[other active repositories](../../findings/2026-12-22-hard-to-find-in-the-active-repos.md).

### Thread: ChatGPT's third live test, fixed — **3 batches landed and live, sb #2501, #2502 and #2503** (2026-12-21)

The report (15 pass, 4 fail, 5 partial, 2 blocked, against `a610346`) named three next fixes; each
became one PR. `MEASURED` for each batch: regression tests, the full superbot suite and
`check_architecture.py --mode strict` exit 0, merged on green CI, and the Railway deploy read through
GraphQL before the next merge. The new screens were not clicked through in Discord, so a re-test is
still owed.

**Restart recovery works** (`MEASURED` in real Discord, 2026-12-21, sb `01651ec`, with the sandbox test
bot in its own two-member server; the channel and all test rows were removed afterwards):
- A one-minute prize session and a one-minute uwulock, bot restarted halfway: both ended on time, the
  recap was posted, and the private channel's permissions came back identical.
- A prize session that ran out and a uwulock switched off while the bot was down: both were settled
  within seconds of the next boot, permissions identical again.

- **sb #2501 — privacy and permissions (both P1).**
  - A **ticket transcript** channel that @everyone can read now shows a warning, and saving it takes
    a second click. The report named the ticket panel; `!ticketsetup` and the setup wizard set the
    same value and now do the same.
  - **`#proof` gets back exactly the permissions it had**, including whether it was synced to its
    category (`services/proof_session.py`, migration 109, `proof_channel_snapshots`). Every way a
    session ends does it: `-prize`, the panel, the timer, a giveaway, a restart. If the permissions
    can't be saved, no access is granted. A failed timed restore tries again after 1, 5 and 15 minutes.
  - Codex round 1: 4 × P1, all real, all fixed with a test each. Three could have left a private
    `#proof` readable by everyone. Round 2: clean.
  - Merge `7b46594`; deploy `eb8ffb6a` SUCCESS, 61 cogs, 0 errors, `Applied migration 109`.
- **sb #2502 — switches that stop what they say they stop.**
  - **Uwulock off** (P1): the setting was only read when a lock was added. The message stage now reads
    it for every message, and switching off ends the running locks, member and server-wide, whichever
    way the setting is written.
  - The **420 egg** no longer answers names (`menno420`), longer numbers or bot commands.
  - Turning **giveaways** off says how many still run and how to cancel them.
  - Codex round 1: 3 × P2, narrow races around flipping the switch twice, all fixed with a test each.
    No round 2, on the owner's word to ask only when it is super important.
  - Merge `68ed398`; deploy `710535aa` SUCCESS, 61 cogs, 0 errors.
- **sb #2503 — screens that show what is stored** (P2).
  - **Time Roles** and Diagnostics now ask one function what a time role is, so an XP reward no longer
    shows at "0 day(s)". A role with both rules reads "30 days **or** level 10, whichever comes first".
    Found on the way: a *paused* XP reward counted as a time role from day 0, so the next role check
    would have given it to every member.
  - The **Word Chain** manager refreshes after deleting a chain or changing a limit.
  - The **setup wizard** starts from the log channels, activity switches, staff role and transcript
    channel already in use. Before, saving made a second `#mod-log` / `#server-log` pair.
  - The reaction-role message picker names embed messages by their title instead of "[embed]".
  - Codex round 1: clean.
  - Merge `dbf2ad8`; deploy `2086593a` SUCCESS, 61 cogs, 0 errors.

**Decided here — the owner may overrule:** switching uwulock off *ends* running locks rather than
pausing them; a public transcript channel is allowed after a second click.

**Known, not fixed** *(the last two were fixed on 2026-12-22, sb #2504)*:
- During a prize session only the winners, the bot and Administrators see `#proof`; other staff get it
  back when it ends.
- A prize session started before sb #2501 has no saved permissions and ends read-only for everyone.
- The prize panel's **Timed Access** button can't finish: `disbot/views/proof_channel.py:52` answers a
  submitted form with a second form, and Discord's docs list that response as "Not available for
  `MODAL_SUBMIT`". It is the only one of the 82 submit handlers that does so directly (`MEASURED`
  over the source at `dbf2ad8`; not pressed in Discord). `!timedprize` uses no form.
- Once set, a ticket transcript channel can be changed but not cleared, anywhere in the bot.

**Next:** [`the 2026-12-22 continuation prompt`](../../prompts/2026-12-22-superbot-and-repo-order-continuation.md)
fixes those two and corrects this page's "FROZEN" *(done 2026-12-22)*.

**Still untested:** what ordinary members can see and do. It needs a second, non-staff account in a
test server. The live test was blocked on it too.

### Thread: state review, swear jar, uwulock v2, giveaways — **6 PRs landed and live, sb #2495–#2500** (2026-12-21)

Owner, live: *"review the current state of the bot and also see if we can add some different
features like the swear jar, and to update the uwu lock so that it can lock a whole server and
also lock people to different kinds of things, like for example make people talk like pirates or
gangsters"*. Each merge's Railway deploy was read through GraphQL before the next `disbot/` merge:
status, cogs loaded, the login, errors, warnings grouped, and migrations applied.

- **The review** (`MEASURED`, deploy `12a5a220` and the deploys before it):
  - The bot is healthy. The real defect was in warnings, not errors: deploy `cdb9b252` logged
    **78 ×** `access_projection: routing axis raised … value out of int32 range`.
  - Guild `1403818012812775506` has `governance.moderator_role` / `trusted_role` stored as
    *channel* bindings (`config_arbitration: binding kind drift`). That is data in that server, the
    owner's to fix in `!settings`; no code was changed.
  - "Unhandled interaction prefix" after restarts is expected residue (clicks on panels opened
    before the restart).
  - BTD6 ingestion back-offs come from the upstream NK feed. They showed as `unexpected_fetch_error`
    in the earlier deploys and as `parse_exception` (races, bosses) in this session's three deploys,
    and are retried by design.
  - All 38 of 38 unit files in `docs/planning/feature-completion/units/` on main after these merges
    (37 before the swear jar added one) read "◐ assessed". None is certified: a live walkthrough and
    the owner's ✔ are pending for every one.
- **sb #2495 — routing lookups with real snowflakes.** `COALESCE($3, -1)` made PostgreSQL type the
  argument int4. Every channel- or category-scope routing lookup raised, and a per-channel cog toggle
  was never read back. The fix casts `$3::bigint`. A second bug in the same path: the setup
  preflight called `is_cog_enabled` positionally (a hidden `TypeError`). Codex P2 on round 1 found
  that the preflight also decoded the wrong draft fields; both are fixed. Merge `55e72c9`; deploy
  `92543f57` SUCCESS, 60 cogs, 0 errors, **zero** int32 warnings.
- **sb #2496 — swear jar, a new subsystem, off by default** (`!settings` → Community → Swear jar).
  - It counts swears per member with the prohibited-word filter's own matcher: leetspeak, stretched
    and spaced letters.
  - The word list is **separate and counting-only**: 25 common swears and no slurs, plus up to 50
    words a server adds. It is not the prohibited list, so the jar never moderates.
  - An optional coin fine (default 0) is capped at the balance and taken in the same transaction as
    the tally. A 🫙 reaction is optional too.
  - Commands: `/swearjar show|reset`, `!swearjar [reset]`.
  - Counts only, never text, so it can post anywhere.
  - Codex round 1 found 3 × P2. Overlapping words counted twice: fixed. Fine and tally not atomic:
    fixed, with a real-Postgres rollback test. The third, a mixed plain-and-spaced spelling counting
    once, was **disclosed, not fixed**: it only ever counts low.
  - Merge `bb570bd`; deploy `b7548397` SUCCESS, **61** cogs, 0 errors, `Applied migration 106`.
- **sb #2497 — uwulock speech styles**: uwu (default), **pirate**, **gangster**.
  - Gangster is the 1930s movie-mobster register (dough, the coppers, "See?"). It is slang only and
    never respells a real accent; a test pins that.
  - `/uwulock add … [style]`, plus a `default_style` setting. All three styles share uwu's
    protected-span skeleton, and uwu output is byte-identical to v1.
  - Migration 107 adds `style DEFAULT 'uwu'`, so every v1 lock keeps working.
  - Codex was **clean on round 1**. Merge `05736a9`; deploy `46d6d925` SUCCESS, 61 cogs, 0 errors,
    `Applied migration 107`.
- **sb #2498 — whole-server lock**: `/uwulock server start [minutes] [style]` and `stop`,
  `!uwulock server [stop]`. They need **Manage Server and Manage Messages**, because Discord
  shows `/uwulock` only to Manage Messages holders.
  - Staff (Manage Messages), bots, and anyone whose permissions can't be read are exempt. A member's
    own lock wins.
  - A per-channel burst budget (5 relays / 5 s) leaves messages as written in a busy channel.
  - The recap names no one and pings no one.
  - It is one row under user id 0, so there is no migration, and it doesn't count toward the member
    limit.
  - Codex round 1 found 2 × P2, both fixed with tests: Manage-Server-only staff couldn't see the
    subgroup (hence both permissions), and declined messages spent budget slots.
  - Merge `6fc2138`; deploy `5e2af518` SUCCESS, 61 cogs, 0 errors. Auto-sync added
    `uwulock server`, `uwulock server start` and `uwulock server stop`.
- **Slash sync**: auto-sync compares command *paths* only, by design. sb #2497's new `style` option
  on `/uwulock add` was therefore skipped at deploy `46d6d925` ("already in sync"). sb #2498's deploy
  then ran a full `tree.sync()`, which uploads the whole tree, so the option should be live from
  16:17Z (`REASONED`: Discord's registered commands were not fetched from here). Before that, only
  `!uwulock add … [style]` took a style. If `/uwulock add` shows no `style` choice, run `!syncslash`.

- **sb #2499 — giveaways, inside the proof_channel subsystem, off by default** (owner, live:
  *"there is already a sort of givaway feature in the bot with the prize channel thing, but it
  would be nice if it would be improved"*). The old "giveaway" was staff naming a winner by hand.
  - `/giveaway start <duration> [winners] <prize>` posts an embed with a persistent 🎉 Enter
    button (it survives restarts); a second click offers Leave. `end`, `reroll`, `cancel`, `list`;
    prefix `!giveaway`. Needs Manage Channels. Settings: `giveaways_enabled`,
    `giveaway_grant_proof` (on), `giveaway_proof_minutes` (60).
  - At the end time the bot draws 1–20 winners at random (`secrets`), skipping members who left or
    lost a required role, announces them pinging only the winners, and grants them `#proof` for the
    set minutes. The boot sweep reschedules running giveaways; an overdue one is drawn at once.
  - Three bugs fixed in the old prize lock: `+prize` after `timedprize` left the old timer running
    (ending the new winner's session early); a cancelled timer's cleanup removed its replacement;
    `timedprize` took 0 or negative minutes.
  - **Left as it was, disclosed** (fixed since, sb #2501): lock/unlock still replace `#proof`'s permission overwrites
    wholesale, so a staff-role overwrite on that channel is wiped by `+prize`/`-prize`.
  - Codex round 1 found 4 × P2, all fixed with tests (two on real Postgres): the end and winner
    write weren't one transaction; an unavailable server skipped the retry; two rerolls at once
    could pick the same member; entries were accepted after the deadline or while the draw ran.
    No round 2, on the owner's word to ask only when it is super important.
  - Merge `25df9a0`; deploy `bf112451` SUCCESS, 61 cogs, 0 errors, `Applied migration 108: giveaways`.
- **sb #2500 — the swear jar counts censored spellings** (owner, live, with a screenshot where
  `f*ucks`, `f*uck` and `f*ck` got no 🫙: *"why it blind"*).
  - A run of `*`/`#` hides zero or more letters, so `f*ck`, `f**k`, `f*ucks`, `sh*t`, `b*tch`,
    `a*****e` count, as do symbol swaps (`sh!t`, `$h*t`, `cr@p`). At least half the word must stay
    visible and the token needs a real mask or swap, so `f*k`, `2*3=6`, `*important*`, `cl*ss`,
    `455` stay at zero. Jar only: the prohibited-word filter, which deletes, stays blind to masks.
  - The "now has N swears" lines in that screenshot come from a different swear-jar app, not
    SuperBot; nothing like them was built.
  - No Codex round (a counting-only change). Merge `a610346`; deploy `6d57d986` SUCCESS, 61 cogs,
    0 errors.

**Decided here — the owner may overrule:**
- The jar uses its own counting-only list, not the prohibited list, and the fine defaults to 0.
- Giveaways grant `#proof` to winners for 60 minutes by default; at most 25 running per server.
- The jar counts a masked word only when at least half of it is visible.
- The server lock exempts anyone with Manage Messages.
- The burst budget is 5 per 5 seconds per channel.

**Next (handed off 2026-12-21):** ChatGPT's third live test. Done: see the thread above.

**Still open, owner's call:**
- The two questions from the re-test thread below (automod deletes in the activity log; migrating
  `ai_guild_policy` rows pinned to `deterministic`).
- Which feature comes next. Giveaways are built; still ranked: **AFK** (auto-reply when
  mentioned), **birthdays**, **autoresponders**. **Snipe**
  (the last deleted message) needs a channel-audience rule first.
- ~~Whether `+prize`/`-prize` should keep `#proof`'s own permissions.~~ Done in sb #2501.
- The owner's live walkthrough of each new subsystem, the step that certifies a unit.

### Thread: re-test findings fixed — **4 batches landed and live, sb #2489–#2492** (2026-12-21)

ChatGPT's re-test in "SuperBot Test 2026-12-21" was fixed in four batches, roles first. The
owner's words: *"it will be very easy and intuitive to create and manage roles … and how easily all
settings can be found"*. `MEASURED` for each batch: one PR with regression tests, the full
superbot gate (`check_quality.py --full`, `check_architecture.py --mode strict`) exit 0 before
each push, Codex clean on the head that flipped, merged on green, and the Railway deploy read
directly before the next merge. Every deploy was SUCCESS with 60 cogs loaded, "Logged in", and no
tracebacks or errors.

- **sb #2489 — roles** (deploy `f61fc45c`):
  - The server owner is exempt from the actor-hierarchy check, never from the bot's. The root
    cause was that a role-less owner's top role counted as @everyone.
  - Pickers say how many roles they left out, why, and the fix.
  - Role Hub gains **🧾 Self-Roles** and **⏳ Temp Roles**, a button-only temporary grant.
    `!rolemenu` opens the builder.
  - Re-granting a role supersedes its pending expiry.
  - An XP+time role's day rule now applies.
  - Diagnostics counts only real time roles.
  - Also: `!help assignroles` works; the delete confirmation drops its buttons; the command
    message is no longer offered as a reaction-role target.
- **sb #2490 — settings and logging** (deploy `49483cd2`):
  - A log slot set to a channel @everyone can read is warned about at save time, on the Settings
    page and in Missing channels & roles.
  - Raw paths, reprs and internal words are gone from owner settings screens.
  - Cleanup → **Prohibited words** panel; Community names the Starboard; the cleanup line says
    "(not set — uses the mod channel)".
- **sb #2491 — AI** (deploy `197e3b74`):
  - `!ai status`, readiness and Settings name the one provider replies use and its origin.
    Production routes chat through `AI_ROUTING_GENERAL_NL_ANSWER` (variable names read only), and
    that route was being labelled "bot default". Labels only; routing is unchanged.
  - The BTD6 "I held it back" was not a routing regression. The 09:50:38Z log shows the
    faithfulness guard blocking the model's answer twice: it named Dart Monkey and Monkey Ace and
    gave figures outside the data. Such a blocked answer to the degree-100 question now floors to
    a code-built mechanics answer from `paragon_math`.
- **sb #2492 — small items** (deploy `f63ed5d3`):
  - A real command in the counting channel is no longer deleted and logged as a wrong count.
  - Word Chain states its rule before you submit, and the manager refreshes after a create.
  - Setup step 7 starts with the moderator role saved in step 3.
  - `/setup-status` uses plain words.
  - Codex round 1 found two real P2s, both fixed: an ephemeral panel couldn't refresh through
    the channel endpoint, and Essential Setup shares the session states, so the labels are now
    neutral. Round 2 was clean.

- **sb #2493 — level-ups posted twice** (owner, live, with a screenshot of #economy-log;
  deploy `cdb9b252`, SUCCESS, 60 cogs, no errors). The announcement went to the level-up channel
  (or chat when unset), *and* `post_log_embed` always sent a second copy to the economy log. Now
  there is one message: the level-up channel if set, else the economy log, else chat (only when
  neither is set). Codex was clean on round 1.

- **sb #2494 — uwulock, a new subsystem** (owner, live, after a screenshot of another bot called
  "greed": *"yes, build uwulock"*). Merge `86b44aa`; deploy `12a5a220` SUCCESS, 61 cogs, 0 errors.
  The boot log shows `Applied migration 105: uwulock locks`, and auto-sync added `/uwulock add|list|remove` plus the
  **Uwulock** member menu.
  - Staff lock a member for N minutes (default 10). The locked member's messages are reposted in uwu speak under their
    name through a channel webhook: the send happens first, the delete second, and there are no pings.
  - The member can't lift their own lock.
  - A recap (time, message count, most unhinged line) posts in the lock's channel when the lock ends.
  - It is **off by default**: `!settings` → Uwulock turns it on and sets the default length and the lock limit.
  - Codex round 1 found 4 × P2, all fixed: truncation lost text, the recap could ping @everyone, the
    limit could be raced, and boot recovery wasn't retried. Round 2 found a **P1**: a line written in a
    private channel could be quoted in the public recap. It also found a P2 (unlock forgot the lock
    before the database delete). Both are fixed, each with a regression test.
  - No round 3, by the owner's word (*"If it's not super important don't request another round"*). A
    free-key Gemini check of the round-2 fixes returned 503 three times and did not run.
  - What greed is was researched from listings and search excerpts only: greed.best and top.gg
    answer 403 to the fetcher.
  - Still the owner's to do: turn it on in a server and try it. A live walkthrough is pending in the
    completion cert.
  - Next, at the owner's ask (*"…lock a whole server and also lock people to different kinds of
    things, like … pirates or gangsters"*, plus a swear jar): paste-ready prompt
    [`docs/prompts/2026-12-21-superbot-review-swearjar-uwulock-styles-continuation.md`](../../prompts/2026-12-21-superbot-review-swearjar-uwulock-styles-continuation.md).

Not changed, on purpose:
- image moderation's `403` is the owner's, on platform.openai.com;
- `!rpssettings`, `channel` and thread slots stay out of Settings.

The context-menu "Target message id specified is invalid" was judged a Discord client error on an
unacknowledged message ID (`REASONED`, no code change).

**Open, owner's call:**
- Report #4: moderation deletes are still copied into the activity log. Relabel them "Removed by
  automod: <reason>", or leave them out entirely?
- Should `ai_guild_policy` rows already pinned to `deterministic` be migrated to "follow the bot"?
  Readiness already flags such a pin as an error with the fix.

Next: a ChatGPT re-check in the same server. Paste-ready prompt:
[`docs/prompts/2026-12-22-superbot-retest-chatgpt.md`](../../prompts/2026-12-22-superbot-retest-chatgpt.md).
The per-batch re-check steps are in superbot's `.sessions/2026-12-21-retest-b{1-roles,2-settings,3-ai,4-small}.md`.

### Thread: tickets fail closed; image moderation actually activates — **landed and live, sb #2488** (2026-12-21)

Owner, live: *"find out if the tickets work easily and also the image automod, it should be
activated properly"*. `MEASURED`: merged on green CI. Railway deploy `1b15706d` read directly:
SUCCESS, 60 cogs loaded, no tracebacks. Codex was clean on round 1 and on the final head.

**Tickets.** The setup flow is easy (`!ticketsetup` panel, `/setup` step). One real privacy bug was
fixed:
- Opening a ticket used to create the channel and make it private in a second step. If that step
  failed, the code logged and carried on, so the ticket stayed visible to the category's audience.
  It now deletes the channel and names the missing permissions.
- `!ticket add` on someone who already has access says so.
- `!ticket remove` refuses the opener.
- `!ticketpanel` refuses before setup.

**Image moderation.** The plumbing was live: the cog loads, the SDK is installed, and
`OPENAI_API_KEY` is set on the worker (names only). Three things kept it from working:
- All categories defaulted off, so turning it on did nothing. Sexual, violence and hate now
  default on beneath the master switch, which is still off.
- It relied on OpenAI downloading the image URL. A live probe got `400 image_url_unavailable` on a
  public image, so it now sends the bytes, with the URL as fallback.
- Failures were silent, so `!imagemod` now states the real status and has a managers-only
  **🔎 Test image scanning** button.

It is not switched on for any server, because it sends member images to OpenAI.

`MEASURED` 2026-12-21, after the merge: production's `OPENAI_API_KEY` (read from Railway, compared
by sha256, never printed) is the **same key** as this container's. It is valid (`/v1/models` 200)
but gets `403` from the moderation endpoint for both text and image input. So image moderation
**cannot scan on the live bot** until moderation access is enabled for that key on
platform.openai.com (or the key is replaced and Railway's `OPENAI_API_KEY` updated). Switching it
on before that shows "Active" and blocks nothing; the 🔎 button reports the 403. Owner-only.

Next: a ChatGPT re-test in a fresh server — roles, settings findability, and a re-check of every
fix from sb #2482–#2488. Paste-ready prompt:
[`docs/prompts/2026-12-21-superbot-retest-chatgpt.md`](../../prompts/2026-12-21-superbot-retest-chatgpt.md).

That re-test ran on 2026-12-21 in a new server: 14 of 15 re-checks passed, logging Partly. Roles
are the main obstacle (the server owner can't edit or delete new roles until they hold a higher
role). The report is held by the owner, not committed. Next session's prompt:
[`docs/prompts/2026-12-22-superbot-retest-findings-continuation.md`](../../prompts/2026-12-22-superbot-retest-findings-continuation.md).

### Thread: `!settings` reaches every setting; reaction roles without a message ID — **landed and live, sb #2486 + #2487** (2026-12-21)

Owner, live: settings were reachable only through one path each, and "`settings` itself did not
cover all the settings". Also, fix the report's role items. `MEASURED`: both PRs merged on green
CI, and each Railway deploy was read directly before the next merge: SUCCESS, 60 cogs loaded, no
tracebacks.

- **sb #2486 — Settings reach-all** (deploy `06c110d1`):
  - Every channel and role slot is editable on its feature's Settings page. Changes go through
    `BindingMutationPipeline`, with the same permission check and audit entry as the commands.
  - Feature panels open from named buttons: help desk, counting, word chains, starboard, XP, role
    hub, help editor and cleanup.
  - Ticket, counting, chain and community joined the dropdown.
  - Five summaries that said "Configure in !settings" now have a ⚙️ Change settings button, and
    the Open Panel loop is gone.
  - Owner-facing pages no longer show tier, key or `legacy_kv` text.
  - Codex round 1 found two real bugs, both fixed: a stale XP announce-channel cache after a
    binding edit, and the new button bypassing the Settings Manager kill switch. Round 2 was clean.
- **sb #2487 — reaction roles** (deploy `ef7751ac`):
  - `!reactionroles` alias.
  - `!reactroles` alone opens the panel with its message pickers.
  - New message action **Apps → Add reaction role**, the bot's first non-slash app command.
    Startup auto-sync logged `added=['Add reaction role']`.
  - Ticket transcripts show `@Staff` instead of `<@&id>`.
  - Codex was clean on round 1.

Left out on purpose:
- `!rpssettings` is held in memory only, so a Settings page would promise persistence it doesn't
  have.
- `channel` has admin actions but no settings.
- Thread slots stay command-only.

Not yet done: none of this has been clicked through in a live server. The re-check steps are in
superbot `.sessions/2026-12-21-settings-reach-all.md` and
`.sessions/2026-12-21-reaction-roles-entry.md`.

### Thread: fresh-server test fixes (ChatGPT, 2026-12-20) — **4 batches landed and live, sb #2482–#2485** (2026-12-21)

Owner-directed, unattended overnight. ChatGPT tested the bot end to end in the fresh server
"SuperBot Test 2026-12-20". Each finding was traced in code (and, where possible, in production
logs) before it was fixed. `MEASURED` for each batch: one PR with regression tests, merged on green
CI, then the Railway deploy read directly, SUCCESS with every cog loaded and no tracebacks, before
the next merge.

- **sb #2482 — privacy** (deploy `55ca8542`): message edit/delete logs redact content that the log
  channel's audience can't already see; the bot's own command-cleanup deletes are no longer logged;
  log channels the bot creates are staff-only; a public log channel gets a warning.
- **sb #2483 — AI** (`cf7d8911`): natural-language replies no longer fire on prefix commands, in
  counting/word-chain channels or in open tickets; the default provider is stored as "inherit"
  rather than pinned; `!ai status` reports the provider that actually answers; the ticket-offer
  wording no longer claims a ticket exists before the button is pressed.
- **sb #2484 — broken commands** (`e25d5c21`): Dex button (an empty select value caused HTTP 400,
  plus an invariant test across all views); bare `!deathmatch` opens the panel; new farms no longer
  stay at 0 eggs forever (worse than reported); `!help <group sub>` works; `!economy`, `!counting`
  and `!wordchain` aliases; `!setupstatus`.
- **sb #2485 — setup consistency** (`d3288678`): one shared "N of 6 essentials" count across Check
  my setup, Server Management and `/setup-status` (the help desk now counts); duplicate moderation
  and role-change log entries deduplicated; voice channels allowed in the counter picker; a "Create a
  Staff role" button.

Not reproducible: the bot-duel "This interaction failed". Codex reached its usage limit after #2483's
first round; #2483–#2485 were verified with the free-key Gemini route instead, and the residue is
disclosed on each PR. Open: whether to migrate `ai_guild_policy` rows already pinned to
`deterministic`; the test server's existing public log channels were warned about, not changed;
SuperBot's own bans may still show a third audit entry (unverified); the farm clock-start SQL is
unit-tested only. Full record: superbot `.sessions/2026-12-20-test-report-b{1..4}-*.md`.

### Thread: AI persona — playful, length-matched — **landed and live, sb #2477** (2026-12-19)

Owner-directed live: replies were long and monotone; make the AI fun to chat with,
play along with jokes, do innocent prank requests ("repeat this word 100 times"),
keep abuse guardrails. `MEASURED`: `_BOT_AI_POLICY` in
`disbot/services/ai_instruction_service.py` went from "helpful, terse, factual" to a
witty server regular, with three new rules: tone and length match the message, play
along / do harmless pranks in one message under ~1800 chars, and decline harassment,
slurs, sexual content, doxxing, threats/self-harm, staff impersonation and channel
floods. `_SYSTEM_SAFETY` and BTD6 grounding are unchanged; replies already send with
`AllowedMentions.none()`. Codex round 1 clean; GitHub deployment status for
`9241843` is `success`.

Open: live tone not yet tried in Discord. The container's `RAILWAY_API_KEY` answered
"Not Authorized" on 2026-12-19 (even `me`), so the deploy was read from GitHub's
deployment status instead; the 2026-12-16/17 threads read Railway directly.

### Thread: prohibited-word filter v2 — **landed and live, sb #2476** (2026-12-17)

Owner-directed live (screenshot: a banned `tiktok` evaded as `Tiktoks`, and by
editing a clean message into it). `MEASURED` fixes: plural/possessive matching,
an `on_raw_message_edit` re-check (edited commands keep their exemption), and
deliberate letter-stretch matching in strict mode. Per-word opt-in stem match:
configure `fuck*` to catch `fucking`/`fucker` — blanket suffixes were rejected
because they delete real words (`spic`→`spices`, Codex round 1). Codex: round 1
four findings (incl. a P1 ReDoS), all fixed; round 2 clean. Deployed `ec9a83e`,
Railway SUCCESS, cleanup cog loaded.

Open owner call: whether strict (anti-evasion) mode is ON in his guild was not
read — digit swaps like `Tikt0k` are only caught with it on (`!word` panel).

### Thread: BTD6 data → game v58.1 — **landed and live, sb #2470** (2026-12-16)

Owner-directed live: refresh the bot's BTD6 data from the BTD Mod Helper export
(`Btd6ModHelper/btd6-game-data`) and make the AI answer from it. `MEASURED`:
the repo's own mapper chain reproduced the committed 55.1 data with zero diff
against dump `4e22e586`, then ran against `ecbe17b3` (58.1) — two new towers
(Skywarden, Bloonscrapper), the S.P.I.D.E.R. Monkey paragon, three maps, 11
knowledge points, 16 repriced upgrades. Production reads BTD6 data from
**Postgres** (`BTD6_DATA_BACKEND=postgres`, read 2026-12-16), so the deploy
re-seeds on the `towers.json` `game_version` bump — not on the file change
alone. Pre-existing gaps left for the owner are listed in the sb card
`.sessions/2026-12-16-btd6-data-v58-1.md`.

`MEASURED` after merge (`28f54a3e`): Railway deployment SUCCESS, and the boot
log reads "BTD6 auto-seed: deployed files are a newer game version than the
store — synced 77 blobs", with no drift warning after it.

Next step: none queued; the pre-existing gaps are owner calls. The freeze reading of this repo
("maintenance class only") did not stop a live owner directive; this was one.

### Thread: the rebuild review — **plan written, one owner question open** (2026-09-04)

A full comparative review of this repo against `superbot-next` ran on
2026-09-04 and produced the successor plan:
[`docs/planning/2026-09-04-superbot-rebuild/`](../../planning/2026-09-04-superbot-rebuild/00-README.md).
**It supersedes the comparative and architectural halves of the 2026-08-21 plan
below**, which stays authoritative for nothing it does not still uniquely carry.

Three things it changes about how this repo is read, each re-derived against
the pin `5e3a667b` rather than carried from a prior document:

- **This repo is the donor for guards over the rendered product** —
  reachability, hub actionability, the back-button rule, the always-answer
  fallback at `disbot/bot1.py:540-546`. The 2026-08-21 plan attributed the
  import-direction guard and the provider-neutral AI gateway to
  `superbot-next`; both are **this repo's**, and `sb/kernel/ai/gateway.py:1-6`
  says so in its own header.
- **Its real enforcement locus is `tests/`, not the workflow file.** 44 of 45
  `check_*.py` are driven from `tests/` as libraries behind blocking invariant
  tests; a reviewer reading only the CI workflow will understate this repo
  badly.
- **Three years in it is not the tangle its docs imply** — 0.69 % of lines
  unreachable from the composition root, one `TODO` marker in the whole tree.

Next step: none in this repo. **The review changes nothing here and authorizes
nothing here** — `superbot`, its Railway worker and its Postgres were read-only
throughout and remain the protected surface they were. The open item is one
owner question (`OQ-SUPERBOT-SUCCESSOR-SCOPE`), and the work it unblocks starts
in a new repository, not this one.

### Thread: game-community successor plan — **written, owner confirmation gates remain** (2026-08-21)

The owner asked for a basic game-testing/general game-server bot that keeps the
best of both bots and gives AI more freedom from the start. The resulting
[authoritative pre-repository plan](../../planning/2026-08-21-game-community-bot/README.md)
chooses a clean multi-game repository: this live bot is the behavior/UX oracle,
`superbot-next` is the kernel-pattern donor, and neither existing bot is changed
or used as the development deployment. The server/playtest core comes first;
casino/economy/BTD6 and unrelated content do not transfer.

Next step: confirm the new repository name and create the isolated canonical
home (plan GCB-1/Phase 0). Until then, this thread is only a cross-repo handoff;
the plan owns the pre-build decision and this file owns no product architecture.

### Thread: scheduled-workflow retirement — **landed through #2450**, 2026-08-20

Where it stands: the two frozen-repo pollers are retired — sb **#2446**
(the 2-hourly `dashboard-data-refresh` bake, the ~293-restarts/cycle
source) set the pattern (cron out, `workflow_dispatch` kept, a header note
saying why), and sb **#2450** (`5e3a667b`) applied it to
`ci-rerun-watchdog` (`*/12`) and `pr-conflict-guard` (30-min sweep) —
~170 no-op runs/day gone; runbook rows in `docs/operations/` trued in the
same PR.

**Traps, measured on #2450:** the repo's **auto-merge enabler arms at PR
open** — disable it first or green CI merges before a requested review
answers (it would have, by ~10 minutes); and the runbook tables in
`docs/operations/ci-what-runs-where.md` go stale silently — #2446 left one
of its own rows wrong, found and fixed by #2450's review round.

Next step: none queued. Any remaining scheduled workflow that produces
against a concluded audience is the same class — enumerate before
retiring one at a time (the fm execution card's 💡 idea).

## External workspaces

Pointers, never copies (the § 5.7 shape) — all **null today**: no Drive
folder, ChatGPT workspace, or Gemini notebook is mapped to `superbot` in
any record this session read. Add the pointer here when one exists.
