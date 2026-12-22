# Continuation prompt — SuperBot: improve the bot further, and put the repos in order

> **Status:** `reference` · paste-ready, `continuation-prompt` skill shape. Preflight run
> 2026-12-22 at superbot `dbf2ad8` (live: Railway deploy `2086593a` SUCCESS) and fm `dd8fba8`.
> Written by the session that fixed ChatGPT's third live test (sb #2501–#2503), at the owner's ask.

---

```text
CONTINUE: improve SuperBot (menno420/superbot) further, and put the owner's repositories in better
order. Start the session in fleet-manager and add superbot with add_repo.

BEFORE YOUR FIRST TOOL CALL — state the task back, inline in this same reply, in four labelled
lines (never one fused paragraph, never a question):
  HE SAID — the ask in your own words, one or two sentences.
  ALREADY SETTLED — what the repo already decided about it, naming the file, or "nothing found yet".
  I INFER — the specs, constraints and scope the ask implies, and the follow-on the owner probably
            wants but did not spell out. Labelled inference.
  LEAST SURE — the one reading you are least sure of; he corrects it in a word.
Then begin.

HIS WORDS (2026-12-22)
"improve the bot further and to order the repos a bit more etc."
What he means by order: "make things easier to find and in a more logical place etc, wherever
applicable"

WHERE THINGS STAND (measured 2026-12-22; re-check at HEAD before relying on any of it)
- superbot main = dbf2ad8, live and healthy: 61 cogs, 14 servers, 0 errors. ChatGPT's third live
  test is fixed in sb #2501-#2503. The new screens have not been clicked through in Discord.
- 34 superbot PRs merged since 1 December, 0 in October and November. Yet the front doors still
  call the repo FROZEN: fm docs/ESTATE.md (its superbot row and "the bot" near the end), the top of
  fm docs/repos/superbot/README.md, the banner of superbot docs/current-state.md and superbot
  docs/NEXT-TASKS.md.
- The account holds 29 repositories. docs/ESTATE.md says 28: mornight-library (private) is missing.
  scripts/check_estate_index.py still passes, because it never compares with the live account.
- Open PRs: fleet-manager #1042, #1050 and #1051, all from other sessions; 13 dependabot PRs on
  superbot and 1 on spider-swing. Branches: 148 on fleet-manager, 51 on superbot. How many hold
  unmerged work is not measured.

- Out of place (counted on both main branches):
  - superbot docs/planning/ holds 100 finished plans, marked `historical`, on the same level as the
    live ones. 7 of them are mentioned in disbot/; the other 93 can move without touching the bot.
  - fleet-manager has 65 .md files directly in docs/. 18 are dated snapshots, and 4 of those are still
    in use: fleet-account, owner-reflection, CAPABILITIES-verified and owner-steps-2026-08-21.
  - fleet-manager starts at README.md, then docs/MAP.md. Three older start pages still sit in docs/:
    AGENT_ORIENTATION.md and reading-path.md already send the reader to README.md,
    repo-navigation-map.md is an unfilled template that doesn't.
  - superbot starts at docs/AGENT_ORIENTATION.md. Its map pages are NOT duplicates: navigation-map says
    where code lives, review-map what to review together, sector-map is his own three-tap route, and
    fleet-reading-path covers the other repos. Scripts and .claude/CLAUDE.md name them.
- tools/archive_move.py, the mover his August design asks for, was never built.

READ FIRST (a floor, not a boundary)
- fm docs/repos/superbot/README.md, the top thread "ChatGPT's third live test, fixed": what
  changed, what is known and not fixed. Verified at HEAD.
- fm docs/owner-queue.md, OQ-SUPERBOT-LIVE-PICKS: his open calls, with the defaults in effect.
  Verified at HEAD.
- fm docs/decisions.md, the last entry: what "order the repos" means and what it allows.
- fm docs/planning/2026-08-30-fresh-start-redirect.md, only the parts on the archive folder and on
  archive_move.py: his own rules for moving old files. Snapshot of 2026-08-30.
- superbot docs/planning/feature-completion/README.md: the list of bot units and which are certified.

THE WORK, IN THIS ORDER (one focused PR per step; use CI waits for the next step's reading)
1. Two known bugs, one superbot PR.
   - The prize panel's Timed Access button can't finish. disbot/views/proof_channel.py:52 answers a
     submitted form with a second form, which Discord does not allow. Ask for the minutes in the
     first form. It is the only one of superbot's 82 submit handlers that opens a form directly.
   - A ticket transcript channel can be changed but never cleared: the upsert in
     disbot/utils/db/tickets.py uses COALESCE, so "none" is ignored. Give the ticket panel,
     !ticketsetup and the setup wizard a real "none".
2. Front doors that tell the truth: one fleet-manager PR and one docs-only superbot PR.
   - Replace FROZEN in those places with what is true: live and actively improved; a
     successor is planned and waits on OQ-SUPERBOT-SUCCESSOR-SCOPE. Keep the history, mark it dated.
   - superbot has no root README. Add a short one: what it is, where to start, how to check a change.
   - Bring docs/ESTATE.md up to date against the live account, and make check_estate_index.py able to
     notice a repository that isn't listed.
   - `python3 tools/estate_activity.py refresh` also copies the session-card names of PRIVATE
     repositories into docs/activity/estate-log.md, which is public. Make it leave private
     repositories out before you run it, and check the diff before you commit it.
   - In superbot's .sessions/2026-12-21-live-test-3-configuration.md, "No second round" is wrong:
     Codex also ran on 01651ec, clean.
3. Things in a logical place. One PR for the tool, then one per repo.
   - Build tools/archive_move.py: it finds every mention of a file in the repo, rewrites them all,
     then moves the file. A dry run is the default, and it has tests. Never move a file by hand.
   - superbot: move the finished plans to docs/archive/planning/, so docs/planning/ shows only what is
     live. fleet-manager links to 2 of them (fleet-review-2026-07-11 and
     fleet-centralization-plan-2026-07-11): fix those links too. Leave the 7 that disbot/ mentions:
     editing disbot/ restarts the bot. This replaces the "keep them in place" rule in
     docs/archive/README.md, whose only reason was unbroken links.
   - fleet-manager: move the other 14 dated snapshots, which docs/MAP.md files as records, to the
     archive. Read each one first. If something in it is still needed, move it to the folder of its
     subject instead.
   - One start page per repo. superbot: the new README.md links to docs/AGENT_ORIENTATION.md, which
     already says what each map is for. Don't move or merge the maps. fleet-manager:
     docs/repo-navigation-map.md is an unfilled substrate-kit template. Point it to docs/MAP.md, if
     the kit allows that.
   - Every folder a reader lands in says in its README.md what belongs there and what doesn't.
   - The other active repos: list what is hard to find there. Don't move anything in them yet.
4. Turn the bug classes the live tests keep finding into tests; fix what they uncover. Start with
   the switches, because that is where the uwulock P1 was:
   - every "enabled" setting either is read where the feature runs or says what keeps running;
   - every channel setting that receives private text goes through utils/channel_privacy;
   - every settings panel shows the stored values when it opens on a server that is already set up.
5. Loose ends, as one short list for him: the three open fleet-manager PRs (land, close or hand
   over, each with a reason) and the old branches of both repos, split into "already merged" and
   "holds unmerged work".
6. If he has picked a feature by then, build it. Otherwise stop after 5.
If time runs short, 4 and 6 yield. 1, 2 and 3 don't.

DECIDED (do not re-litigate)
- Order means easier to find and in a more logical place, so files may move, in fleet-manager too.
- No further repo cuts: every repo earns its place (OD-20). Move files, don't merge, archive or
  delete repos. The gated rows superbot-next, superbot-plugin-hello and product-forge stay as they
  are.
- New bot features stay OFF by default per server. Fixes are not features.
- Any feature that quotes or counts member text in a public post needs a channel-audience check.
- Finish and certify existing features before starting new ones (superbot Q-0209), unless he picks.
- Dependabot PRs are parked by doctrine (decision 17 in fm docs/decisions.md). Leave them unless
  he asks.

REJECTED, AND WHY
- Another ChatGPT re-test prompt right now: offered on 2026-12-21, he said "Not now". It can come
  back once there is something new to test.
- Building the new hub `estate` as part of this: he was asked, and answered with the words above.
- Leaving a stub behind for every moved file: his August design rejects it as the same clutter one
  generation later. Rewrite the links; keep a stub only where something outside the repo links in.
- Restoring only part of #proof's permissions: ending a session puts back the whole prior state.

OPEN (his calls; put them in your first reply as short choices, then keep working on the defaults)
- Which feature next: AFK, birthdays or autoresponders? Default: none is built.
- Uwulock off: end running locks (now) or pause them? Public transcript channel: second click (now)
  or refuse? Automod deletes in the activity log: keep (now), relabel, or leave out?
- That superbot is no longer frozen is inferred from this month's work. No record says it in his
  words. State it in your first reply; if he agrees, record it as his decision.
- During a prize session, staff who aren't admins can't see #proof. Keep it, or let them in?
- Has the EAP mail been sent? If yes, the program's NOW pointer (E1) is stale: update it in step 2.

LIVE-BOT RULES
- Merging anything under superbot disbot/ restarts the LIVE bot. After each such merge, read the
  Railway deploy (SUCCESS, cogs loaded, one login, no errors, migrations) before the next one. If it
  looks broken, revert first. If you can't check, say so and don't stack merges.
- Railway: GraphQL at https://backboard.railway.com/graphql/v2 with a curl-like User-Agent;
  RAILWAY_PROJECT_ID, RAILWAY_SERVICE_ID and RAILWAY_ENVIRONMENT_ID are in the env. The proxy may
  add the credential: try "Authorization: Bearer dummy" first. Never print variable values and never
  run `railway ... apply`.
- Don't break: the prohibited-word filter, tickets, XP, reaction roles, polls, reminders, economy,
  blackjack, RPS, fishing, mining, BTD6, Limbus menus, uwulock, the swear jar, giveaways.
- Codex: ask with "@codex review" when a change is risky, at most 3 rounds per PR, and never merge
  before it answers. His words: "If it's not super important don't request another round".
- The unfinished session card is what holds a superbot PR. The do-not-automerge label does not stop
  auto-merge once the PR is open; put it on before you push the finished card, or an automatic Codex
  review starts.

YOUR FIRST STEP
Write the failing test for Timed Access: submit the winner form with timed on and assert that no
second form is opened and that access is granted for the given minutes. Then fix it.

DONE WHEN
- Each superbot PR: `python3.10 scripts/check_quality.py --full` and
  `python3.10 scripts/check_architecture.py --mode strict` exit 0, merged on green, and for disbot/
  changes the deploy read healthy.
- A cold session that opens docs/ESTATE.md or superbot's README learns that the bot is live and
  actively improved, and the index lists every repository of the account.
- From each repo's README, these are at most three clicks away: the live plan, his open questions,
  how a bot feature works, what the last session did, and which repo holds a given project. Walk them
  and report the clicks. No link in either repo is broken by a move.
- Each fleet-manager PR: `python3 bootstrap.py check --strict` exits 0, and it is merged.
- He has the loose-ends list.

OUT OF SCOPE
- Deleting branches or repos, archiving, or closing other sessions' PRs before he has seen the list.
- superbot's .claude/CLAUDE.md (read-only), Railway service config, the OpenAI key and image
  moderation (left off at his request).
- mornight-library's contents. It is private and fleet-manager is public: in the index, write only
  its name and "private", and ask him before adding anything more.
- superbot-next, spider-bot, the new hub, the successor plan, and `ruff format` on superbot's tests/.

LESSONS FROM THE LAST SESSION
- A report names one screen; the same bug usually sits in every other place that writes the setting.
  List them all before fixing (one ticket finding became three fixes).
- Check a cause before recording it. The note on why the do-not-automerge label failed was wrong,
  because the order of events was assumed instead of read.
- The sandbox test bot (superbot's verify-bot skill) can prove restart recovery on real Discord
  without a user. What ordinary members see still needs a second, non-staff account from him.

CLOSE WITH
superbot: its session-close skill (unfinished card first, telemetry/model-usage.jsonl line, card
finished last). fleet-manager: the superbot thread in docs/repos/superbot/README.md, the owner queue
if one of his calls changed (then `python3 tools/gen_owner_index.py`), and a session card. Drive
every PR you open to merged or closed, and poll its checks inside the turn.
```
