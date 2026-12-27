# fleet-manager — the estate router and records home

fleet-manager is the owner's **router and records home**. It helps a fresh
session find the right repository, learn where the last session left off, and
locate the estate-wide records that genuinely belong here. Product truth stays
in each product repository; this repo points to it instead of copying it.

Canonical purpose and boundaries: [`docs/intent.md`](docs/intent.md).
The full map of everything here, one line per area: [`docs/MAP.md`](docs/MAP.md).

## Choose a route

Finish your own approved work through review and merge when checks pass. Respect explicit holds and release restrictions. Summarize the result and any remaining blockers in chat.

For a single product, read its row and the top of its linked entry. Then switch to the product repository. Check its instructions, current state, work queue, claims, open PRs and relevant session cards. Stop here once you know who owns the work and where to verify it. If the route is unclear, check the [estate index](docs/ESTATE.md) and flag the gap.

| Task | Start here |
|---|---|
| SuperBot, including its live panel and public site | [SuperBot entry](docs/repos/superbot/README.md) → [product README](https://github.com/menno420/superbot/blob/main/README.md). Check service source before editing web code. |
| Spider Swing game | [Game entry](docs/repos/spider-swing/README.md) → [game repository](https://github.com/menno420/spider-swing). The Discord bot is separate. |
| Other web work | Identify the hostname and deployment source first. Use the [websites entry](docs/repos/websites/README.md) only for surfaces owned there. |
| Laptop setup | On the laptop use the OneDrive Hub README, capability records and local checkout claims. A cloud session should state which facts need local verification. |
| Cross-repository change | Read the affected [index rows](docs/ESTATE.md), then confirm each side's owner, interface, rollout order and open work. Link the product PRs. |
| Historical research | Use the [map](docs/MAP.md) and dated records. The autonomous program ended in July 2026. |

For changes to shared policy, estate planning or a hub migration, follow the full route below. The root `AGENTS.md` is a successor proposal pending cutover.

## The story in 60 seconds — why this repo exists

The owner runs a personal estate of ~20 repositories (games, a Discord bot,
websites, tooling), built up since **2025-08** — that pre-history is most of the
estate's life. In **July 2026** (07-07 → 07-21) it ran at full intensity as an
**autonomous-Projects program** on Claude Code's **Early Access Program (EAP)**:
parallel Claude "seats", each owning a repo, coordinated from here — which is why
this repo is full of rosters, prompts, ORDERs and telemetry. The EAP concluded
and **the program closed on 2026-07-21**. The seats no longer exist. The last task from that era, **E1**, his own final EAP review
email, is done: he sent it on 2026-09-19.

Since then everything runs in **regular owner-directed sessions, one finished
thing at a time**, working the [consolidation program](docs/planning/2026-07-26-consolidation-program.md).
What he is working on and why: **methods and enforcement before high-value
product work** (OD-13 — make sessions reliable first, via the
[agent-operating-environment roadmap](docs/planning/2026-08-08-agent-operating-environment-roadmap.md)),
with **spider-swing and the superbot repos as the important products** (OD-15).
Most of what you can see here is therefore **memory, not instruction** — the
[map](docs/MAP.md) marks every area CORE, TASK or RECORD so you always know
which you are holding.

## Full estate review — six steps

Use this order for estate-wide orientation. Step 4 includes the roadmap and redirect.

1. **This README** — purpose, the story, this list, the map.
2. **[`docs/intent.md`](docs/intent.md)** — *why the repo exists*: what
   "working" means to the owner, the non-goals, who does what across
   Claude / ChatGPT / Gemini / Grok / Codex. His words, labelled.
3. **[`docs/current-state.md`](docs/current-state.md)** — *what is true now*:
   live state, work state, what shipped recently.
4. **[The consolidation program](docs/planning/2026-07-26-consolidation-program.md)**
   — *the goals and the plan*: the owner-directive table (OD-1…OD-15), the step
   tracks, the NOW pointer and its standing corrections. It is a `living-ledger`
   and **the** plan — OD-13/14/15 are dated 2026-08-08/10 and the actionable work
   derives from its NOW pointer. **Read it together with
   [the agent-operating-environment roadmap](docs/planning/2026-08-08-agent-operating-environment-roadmap.md)**:
   the roadmap is the methods-and-enforcement subplan that `OD-13` prioritises
   *ahead of* the lettered product steps — not a replacement for the program. A
   session that reads only the program learns the steps but not that OD-13 puts
   the roadmap's phases first. **Execution target redirected 2026-08-30
   (owner-live): the plan executes in a fresh hub repository and this repo
   becomes the read-only archive — read
   [the fresh-start redirect](docs/planning/2026-08-30-fresh-start-redirect.md)
   with both.**
5. **[`docs/fleet-account-2026-07-26.md`](docs/fleet-account-2026-07-26.md)** —
   *how it came to existence*: the EAP story from 2025-08 to the close,
   owner-reviewed. Read once; do not re-derive the history.
6. **[`docs/owner-reflection-2026-07-21.md`](docs/owner-reflection-2026-07-21.md)**
   — *how the owner thinks*: verification over capability, decide rather than
   default to asking.

After those reads, a session must be able to state without guessing: what this
repo is for, what era it is in, what the owner is working on and why, and what
the next actionable step is. If it cannot, the front door is defective — record
the missing fact rather than compensating by searching harder.

Claude Code also auto-loads [`.claude/CLAUDE.md`](.claude/CLAUDE.md) (hooks,
skills, capabilities, the deeper task-routed path). Other surfaces may not load
anything — this README is deliberately surface-neutral.

## Live map (TASK tier — read when the task touches them)

| Need | Canonical place |
|---|---|
| Everything, one line per area | [`docs/MAP.md`](docs/MAP.md) |
| Why this repo exists and how to decide | [`docs/intent.md`](docs/intent.md) |
| Live hub state | [`docs/current-state.md`](docs/current-state.md) |
| Program progress and next action | [Consolidation program](docs/planning/2026-07-26-consolidation-program.md) |
| Owner-only decisions and manual actions | [`docs/owner-queue.md`](docs/owner-queue.md) |
| **Which repo owns a request** — every repository, one line each | [`docs/ESTATE.md`](docs/ESTATE.md) |
| **What every session did, wherever it ran** (local + cloud) | [`docs/activity/`](docs/activity/README.md) |
| Repository-specific owner feedback — active + preserved history | [`docs/owner-comments/`](docs/owner-comments/README.md) |
| Per-repo entry points and handoffs | [`docs/repos/`](docs/repos/README.md) |
| Verified capabilities and route facts | [`docs/CAPABILITIES.md`](docs/CAPABILITIES.md) |
| Decisions ledger | [`docs/decisions.md`](docs/decisions.md) |
| What is wrong with this repo (edit-pass worklist) | [the full-read audit](docs/audits/2026-08-10-full-read/README.md) |
| Session landing procedure | [`.claude/skills/session-close/SKILL.md`](.claude/skills/session-close/SKILL.md) |

## Historical map (RECORD tier)

The autonomous program's apparatus is preserved, era-bannered, and never a live
channel: [`docs/PROJECT-CLOSEOUT.md`](docs/PROJECT-CLOSEOUT.md) (the hub
closeout) · [`docs/roster.md`](docs/roster.md) · [`control/`](control/README.md) ·
[`telemetry/`](telemetry/README.md) · [`projects/`](projects/README.md) ·
[`docs/prompts/`](docs/prompts/README.md) *(mixed — its live exceptions are
enumerated in ONE place, the top of [its own README](docs/prompts/README.md):
the two ChatGPT instruction sets, the curious-research review prompt, and the
2026-09-02/03 continuation prompts — seven files as of 2026-09-03; this line used
to keep its own list and fell one file behind twice)*.
Never use the historical parts to answer "what is
happening now?" — the [map](docs/MAP.md) lists every RECORD area.

The current files above always win over a dated snapshot. Source and merged
repository state win over every document.
