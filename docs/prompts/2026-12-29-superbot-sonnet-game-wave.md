# SuperBot game wave — four Sonnet session prompts (2026-12-29)

> **Status:** `reference`

Written on the owner's ask of 29 December 2026 to test what Sonnet 5.6 can carry, and at what cost,
next to Opus 5.6. Checked against superbot `1057a8a` and its open PRs that day.

## How to start them

- One new session per prompt, with **only `superbot` selected**, so its rules and hooks load.
- Model **Sonnet 5.6**, effort **high** (the same effort for any Opus run you compare with).
- Copy one whole block. Prompt 1 contains the word that switches multi-agent mode on.
- All four can run at once: their files are separate. All four end as **draft PRs that do not ship**
  until you release them.

## The comparison

Run **prompt 3** a second time on Opus 5.6 and change its slug to `fight-gear-opus`. It is the best
pair: bounded, and the simulator gives numbers instead of opinions. Then have one Opus session judge
both PRs without being told which is which.

Per token, Sonnet 5.6 costs half of Opus 5.6 at API list price ($2/$10 against $4/$20 per million in/out,
cache reads $0.10 against $0.20; table cached 2026-12-10). So Sonnet only saves money if it needs less
than twice the tokens for the same accepted result, fix rounds included. A session cannot read its own
spend here; take it from your usage page.

## Prompt 1 — Dungeon Master (multi-agent)

```text
BUILD: make the AI Dungeon Master direct the adventure, and give it more to run (slug: dungeon-master).

BEFORE YOUR FIRST TOOL CALL, state back in a few sentences what you think the task is: the goal,
the limits it implies and the follow-on the owner probably wants. Do not ask it as a question; then begin.

CONTEXT
This session has one repository: menno420/superbot (live Discord bot). Follow its CLAUDE.md and
docs/AGENT_ORIENTATION.md. Owner request, 29 December 2026: "improving the bots game and RPG feel
and the dungeon master etc." Source and open PRs beat this prompt; check what it says before relying on it.

OTHER WORK IN FLIGHT
Nine ChatGPT sessions (01-09) hold draft PRs #2807-#2819; #2729, #2740, #2760 and #2770 are also held.
They are waiting for one coordinated release. Read their current file lists before you edit.
- Do not edit a file that any open PR changes. If you truly need to, stop and say which and why.
- Never edit disbot/core/runtime/ai/**, disbot/views/profile/**, dashboard/data/**,
  disbot/data/json/command_texts.json or setting_names.json. So: no new commands and no new settings.
- No database migration (the next numbers are contested by held PRs). If you need one, stop and say why.
- telemetry/model-usage.jsonl: append your own line only.
- Do not edit docs/current-state.md, docs/NEXT-TASKS.md or docs/bot-changelog.md: put the player-facing
  changelog lines in your PR body. Update parity goldens only for screens you changed. If CI asks for a
  regenerated export, say so instead of editing it.
- Three more sessions from this same wave run beside you. Stay inside YOUR FILES.

LANDING (release hold: merging anything under disbot/** restarts the live bot)
- Branch claude/<your-slug>. First commit: claim file docs/owner/claims/<branch with / as __>.md and a
  born-red .sessions/2026-12-29-<slug>.md.
- Open a DRAFT PR with the label do-not-automerge set as it opens. Never merge, deploy, or touch Railway.
- At the end flip the card to complete so CI can be green. Keep the PR draft and keep the claim file.

RULES
- No paid AI calls; tests use fakes. No raising of AI limits. No paywall or pay-to-win (Q-0190).
- No Discord access is assumed. Say what you did not try live.
- Do not request a Codex review.

VERIFY (CI runs Python 3.10; if it is missing, try `uv venv --python 3.10` and say what you used)
  python3.10 scripts/check_quality.py --full
  python3.10 scripts/check_architecture.py --mode strict
Report real exit codes, never through a pipe. Then wait until every CI check on the PR has finished.

END WITH THIS REPORT (in chat and in the PR body; it is used to judge this run)
1. Each requirement by number: done / partly / not done.
2. Checks run, with exit codes, and the CI result.
3. Mistakes you made and fixed, and how many tries the failing parts took.
4. What you did not verify.
5. Subagents used, start time and end time.

ultracode

READ FIRST: docs/subsystems/adventure.md and docs/planning/adventure-engine-plan-2026-12-24.md.
Phase 2c ("it directs") is approved under Q-0279 and not built.

FOLLOW THIS PATTERN: disbot/services/adventure/storyteller.py (bounded AI, the written text when it fails).

YOUR FILES: disbot/services/adventure/**, disbot/services/adventure_service.py, disbot/utils/db/adventure*.py
(keep the signature of endings()), disbot/views/adventure/**, disbot/cogs/adventure_cog.py, disbot/cogs/adventure/**, disbot/data/adventure/**,
tools/game_sim/adventure_sim.py, adventure tests (add new files; #2817 edits tests/unit/cogs/test_adventure.py),
docs/subsystems/adventure.md. Read-only: services/fights/** (another session owns it).

REQUIREMENTS
1. Between scenes the Dungeon Master chooses from a menu written in the story file: a side scene, an enemy,
   a find, or nothing. Code validates the menu and applies the result. The AI never supplies a number or key.
2. With AI off, late, over budget or answering nonsense, the story still plays. A test proves no answer can
   change health, items or the scene outside the menu. Calls count against the existing limits and use the
   existing adventure AI task (a new task would mean editing held routing code: stop instead).
3. The two written stories get menus. A running adventure from before the change still loads and finishes.
4. One new story in a clearly different setting, data only, with at least one riddle-like choice.
5. The storyteller reads like a Dungeon Master: it refers back to earlier choices, using only the journal.
6. story.check passes and the simulator shows every story ends and stays about as winnable as before.

HOW TO RUN IT (keep it small: at most 8 agents in total, at most 4 at once, one round)
- You are the coordinator. First build the menu format and its validation yourself and commit it.
- Then file-disjoint workers: director code; menus for the two stories; the new story; storyteller voice.
- Then at most two reviewers: one tries to break requirement 2, one replays all stories with the simulator.
- Set the model on every agent to sonnet. This run tests Sonnet, so no Opus verifier or judge.
- Give each agent its exact files and a stop condition. Fix what reviewers find yourself; no second fleet.
- If you have no Workflow tool, use ordinary subagents with the same limits.
- One branch, one PR.

EXPLICITLY NOT IN SCOPE: heroes kept between stories, team against team, raids, gear, coins or game XP.

ACCEPTANCE: the six requirements, covered by tests, plus the simulator table in the PR body.
```

## Prompt 2 — Your hero

```text
BUILD: give every player a hero with a history that is visible on the Character screen (slug: hero-record).

BEFORE YOUR FIRST TOOL CALL, state back in a few sentences what you think the task is: the goal,
the limits it implies and the follow-on the owner probably wants. Do not ask it as a question; then begin.

CONTEXT
This session has one repository: menno420/superbot (live Discord bot). Follow its CLAUDE.md and
docs/AGENT_ORIENTATION.md. Owner request, 29 December 2026: "improving the bots game and RPG feel
and the dungeon master etc." Source and open PRs beat this prompt; check what it says before relying on it.

OTHER WORK IN FLIGHT
Nine ChatGPT sessions (01-09) hold draft PRs #2807-#2819; #2729, #2740, #2760 and #2770 are also held.
They are waiting for one coordinated release. Read their current file lists before you edit.
- Do not edit a file that any open PR changes. If you truly need to, stop and say which and why.
- Never edit disbot/core/runtime/ai/**, disbot/views/profile/**, dashboard/data/**,
  disbot/data/json/command_texts.json or setting_names.json. So: no new commands and no new settings.
- No database migration (the next numbers are contested by held PRs). If you need one, stop and say why.
- telemetry/model-usage.jsonl: append your own line only.
- Do not edit docs/current-state.md, docs/NEXT-TASKS.md or docs/bot-changelog.md: put the player-facing
  changelog lines in your PR body. Update parity goldens only for screens you changed. If CI asks for a
  regenerated export, say so instead of editing it.
- Three more sessions from this same wave run beside you. Stay inside YOUR FILES.

LANDING (release hold: merging anything under disbot/** restarts the live bot)
- Branch claude/<your-slug>. First commit: claim file docs/owner/claims/<branch with / as __>.md and a
  born-red .sessions/2026-12-29-<slug>.md.
- Open a DRAFT PR with the label do-not-automerge set as it opens. Never merge, deploy, or touch Railway.
- At the end flip the card to complete so CI can be green. Keep the PR draft and keep the claim file.

RULES
- No paid AI calls; tests use fakes. No raising of AI limits. No paywall or pay-to-win (Q-0190).
- No Discord access is assumed. Say what you did not try live.
- Do not request a Codex review.

VERIFY (CI runs Python 3.10; if it is missing, try `uv venv --python 3.10` and say what you used)
  python3.10 scripts/check_quality.py --full
  python3.10 scripts/check_architecture.py --mode strict
Report real exit codes, never through a pipe. Then wait until every CI check on the PR has finished.

END WITH THIS REPORT (in chat and in the PR body; it is used to judge this run)
1. Each requirement by number: done / partly / not done.
2. Checks run, with exit codes, and the CI result.
3. Mistakes you made and fixed, and how many tries the failing parts took.
4. What you did not verify.
5. Subagents used, start time and end time.

READ FIRST: docs/planning/characters-and-skills-plan-2026-12-24.md and docs/subsystems/adventure.md
(phase 4 of the adventure plan, "Your own hero").

FOLLOW THIS PATTERN: disbot/services/title_service.py (earned things are derived from stored data, never granted).

YOUR FILES: disbot/views/mining/character_panel.py, character_hub.py, titles_panel.py, skills_panel.py,
disbot/utils/character_render.py, character_card.py, disbot/utils/mining/titles.py,
disbot/services/character_service.py, title_service.py, a new hero_record service and a new read-only query
module under disbot/utils/db/, their tests. Read-only: adventure code and utils/db/adventure.py.

REQUIREMENTS
1. The Character screen shows the hero's story: adventures finished, endings found, and other deeds that
   are already stored. Show only what the data can prove.
2. At least six new titles earned from those deeds, using the existing equip flow.
3. The screen makes clear what to do next to grow (nearest title, nearest skill point).
4. Works for a new member with nothing, for the Wanderer, and for a member with a long history.
5. Another member's private data is not exposed; buttons stay bound to who opened them.

EXPLICITLY NOT IN SCOPE: copying mining gear into adventures, rewards in XP or coins, changes to adventures,
the My SuperBot profile screens.

ACCEPTANCE: tests for each requirement, and before/after of the screen (text or rendered image) in the PR.
```

## Prompt 3 — Fights and gear

```text
BUILD: finish fights: staffs, bows and robes, with balance you can re-run (slug: fight-gear).

BEFORE YOUR FIRST TOOL CALL, state back in a few sentences what you think the task is: the goal,
the limits it implies and the follow-on the owner probably wants. Do not ask it as a question; then begin.

CONTEXT
This session has one repository: menno420/superbot (live Discord bot). Follow its CLAUDE.md and
docs/AGENT_ORIENTATION.md. Owner request, 29 December 2026: "improving the bots game and RPG feel
and the dungeon master etc." Source and open PRs beat this prompt; check what it says before relying on it.

OTHER WORK IN FLIGHT
Nine ChatGPT sessions (01-09) hold draft PRs #2807-#2819; #2729, #2740, #2760 and #2770 are also held.
They are waiting for one coordinated release. Read their current file lists before you edit.
- Do not edit a file that any open PR changes. If you truly need to, stop and say which and why.
- Never edit disbot/core/runtime/ai/**, disbot/views/profile/**, dashboard/data/**,
  disbot/data/json/command_texts.json or setting_names.json. So: no new commands and no new settings.
- No database migration (the next numbers are contested by held PRs). If you need one, stop and say why.
- telemetry/model-usage.jsonl: append your own line only.
- Do not edit docs/current-state.md, docs/NEXT-TASKS.md or docs/bot-changelog.md: put the player-facing
  changelog lines in your PR body. Update parity goldens only for screens you changed. If CI asks for a
  regenerated export, say so instead of editing it.
- Three more sessions from this same wave run beside you. Stay inside YOUR FILES.

LANDING (release hold: merging anything under disbot/** restarts the live bot)
- Branch claude/<your-slug>. First commit: claim file docs/owner/claims/<branch with / as __>.md and a
  born-red .sessions/2026-12-29-<slug>.md.
- Open a DRAFT PR with the label do-not-automerge set as it opens. Never merge, deploy, or touch Railway.
- At the end flip the card to complete so CI can be green. Keep the PR draft and keep the claim file.

RULES
- No paid AI calls; tests use fakes. No raising of AI limits. No paywall or pay-to-win (Q-0190).
- No Discord access is assumed. Say what you did not try live.
- Do not request a Codex review.

VERIFY (CI runs Python 3.10; if it is missing, try `uv venv --python 3.10` and say what you used)
  python3.10 scripts/check_quality.py --full
  python3.10 scripts/check_architecture.py --mode strict
Report real exit codes, never through a pipe. Then wait until every CI check on the PR has finished.

END WITH THIS REPORT (in chat and in the PR body; it is used to judge this run)
1. Each requirement by number: done / partly / not done.
2. Checks run, with exit codes, and the CI result.
3. Mistakes you made and fixed, and how many tries the failing parts took.
4. What you did not verify.
5. Subagents used, start time and end time.

READ FIRST: docs/planning/characters-and-skills-plan-2026-12-24.md, "Built: the fight engine" through
"Built: mixed teams". Staffs, bows and robes are what is left of that plan.

FOLLOW THIS PATTERN: tools/game_sim/adventure_sim.py. The original fight measuring scripts are not in the
repo, so write a fight simulator under tools/game_sim/ first and reproduce today's numbers before changing any.

YOUR FILES: disbot/services/fights/**, disbot/services/duel_run.py, disbot/services/mining_workflow.py (only to obtain the items), disbot/utils/equipment.py,
disbot/utils/mining/ (items, loadout, market, names, taxonomy, recipes, workshop),
disbot/views/mining/gear_panel.py, workshop_*.py, market_panel.py, disbot/views/games/fight_screen.py,
deathmatch_panel.py, deathmatch_run.py, tools/game_sim/ (a new file), their tests.
Not yours: cogs/deathmatch_cog.py, game_state and wager code (held PR #2817), and the adventure files.

REQUIREMENTS
1. Members can obtain, equip and see staffs, bows and robes; each changes how a fight plays
   (magic and trick styles), not only the numbers.
2. No build dominates: the simulator shows equal-tier builds between 40% and 60% against each other with
   good play, or says which pairs are outside and why.
3. Existing gear keeps its value. Equal duels and endless runs stay equal (no gear advantage).
4. Fight messages say what happened in a way that feels like a fight, in few words.
5. Adventure tests still pass and the adventure simulator does not move by more than a few points,
   because adventures share the engine. Keep its public interface.

EXPLICITLY NOT IN SCOPE: new currencies, price changes to existing items, team-versus-team, creature battles.

ACCEPTANCE: the five requirements, with the simulator table before and after in the PR body.
```

## Prompt 4 — World and first quest

```text
BUILD: make the Explore world the front door of the RPG and give a new hero a first quest (slug: first-quest).

BEFORE YOUR FIRST TOOL CALL, state back in a few sentences what you think the task is: the goal,
the limits it implies and the follow-on the owner probably wants. Do not ask it as a question; then begin.

CONTEXT
This session has one repository: menno420/superbot (live Discord bot). Follow its CLAUDE.md and
docs/AGENT_ORIENTATION.md. Owner request, 29 December 2026: "improving the bots game and RPG feel
and the dungeon master etc." Source and open PRs beat this prompt; check what it says before relying on it.

OTHER WORK IN FLIGHT
Nine ChatGPT sessions (01-09) hold draft PRs #2807-#2819; #2729, #2740, #2760 and #2770 are also held.
They are waiting for one coordinated release. Read their current file lists before you edit.
- Do not edit a file that any open PR changes. If you truly need to, stop and say which and why.
- Never edit disbot/core/runtime/ai/**, disbot/views/profile/**, dashboard/data/**,
  disbot/data/json/command_texts.json or setting_names.json. So: no new commands and no new settings.
- No database migration (the next numbers are contested by held PRs). If you need one, stop and say why.
- telemetry/model-usage.jsonl: append your own line only.
- Do not edit docs/current-state.md, docs/NEXT-TASKS.md or docs/bot-changelog.md: put the player-facing
  changelog lines in your PR body. Update parity goldens only for screens you changed. If CI asks for a
  regenerated export, say so instead of editing it.
- Three more sessions from this same wave run beside you. Stay inside YOUR FILES.

LANDING (release hold: merging anything under disbot/** restarts the live bot)
- Branch claude/<your-slug>. First commit: claim file docs/owner/claims/<branch with / as __>.md and a
  born-red .sessions/2026-12-29-<slug>.md.
- Open a DRAFT PR with the label do-not-automerge set as it opens. Never merge, deploy, or touch Railway.
- At the end flip the card to complete so CI can be green. Keep the PR draft and keep the claim file.

RULES
- No paid AI calls; tests use fakes. No raising of AI limits. No paywall or pay-to-win (Q-0190).
- No Discord access is assumed. Say what you did not try live.
- Do not request a Codex review.

VERIFY (CI runs Python 3.10; if it is missing, try `uv venv --python 3.10` and say what you used)
  python3.10 scripts/check_quality.py --full
  python3.10 scripts/check_architecture.py --mode strict
Report real exit codes, never through a pipe. Then wait until every CI check on the PR has finished.

END WITH THIS REPORT (in chat and in the PR body; it is used to judge this run)
1. Each requirement by number: done / partly / not done.
2. Checks run, with exit codes, and the CI result.
3. Mistakes you made and fixed, and how many tries the failing parts took.
4. What you did not verify.
5. Subagents used, start time and end time.

READ FIRST: docs/subsystems/games.md (Federated Explore world spine), docs/subsystems/new-member-start.md,
and docs/NEXT-TASKS.md row 9. NEXT-TASKS puts quests after a three-player test; the owner's request of
29 December puts a small, reward-free first quest ahead of that. Note it in your PR.

FOLLOW THIS PATTERN: disbot/services/world_registry.py with disbot/views/explore/world_hub.py.

YOUR FILES: disbot/views/explore/**, disbot/services/world_registry.py, disbot/cogs/games_cog.py,
disbot/views/games/hub.py, disbot/services/task_finder.py, a new quest service, its view and a new read-only
query module, their tests. Other cogs and services: call them, do not edit them.

REQUIREMENTS
1. A short quest of about five steps (choose a hero, mine, fish, catch a creature, finish a fight or an
   adventure). Progress comes from records that already exist; nothing new is stored and nothing is paid out.
2. Each step has one button that takes the player straight there.
3. The Explore hub shows the quest, who your hero is and what to do next, and reads like one world.
4. A server where a game is turned off or a channel forbids it never offers that step.
5. Old panels and other members' clicks behave safely.

EXPLICITLY NOT IN SCOPE: coins, XP, items, new commands, a map, changes to the games themselves.

ACCEPTANCE: tests for each requirement, and the new player's journey written out step by step in the PR.
```
