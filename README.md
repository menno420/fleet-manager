# Fleet Manager

Start here to find a project, see who is working on it or trace a decision. Fleet Manager owns cross-project guidance and records. Each product owns its implementation, backlog and release instructions.

[What matters now](docs/planning/2026-07-26-consolidation-program.md#current-step) · [Waiting on Menno](owner/README.md) · [All repositories](docs/ESTATE.md) · [Where to file something](docs/MAP.md#where-to-write) · [Open Fleet work](https://github.com/menno420/fleet-manager/pulls)

## Choose a route

For product work, open the relevant entry, then the product repository. Verify local instructions, current state, queue, outstanding owner feedback, open PRs, claims and recent session notes there. Stop reading Fleet when ownership and the verification path are clear.

| I want to… | Start here |
|---|---|
| Improve SuperBot, its live dashboard or public site | [SuperBot entry](docs/repos/superbot/README.md) → [product](https://github.com/menno420/superbot/blob/main/README.md). Check deployed source before web edits. |
| Work on Slingy Spider | [Spider Swing entry](docs/repos/spider-swing/README.md) → [game](https://github.com/menno420/spider-swing) and [game status](https://github.com/menno420/spider-swing/blob/main/docs/current-state.md). The [community bot](docs/repos/spider-bot/README.md) is separate. |
| Change another website | [Match hostname and source](docs/repos/websites/README.md). Names like dashboard occur in several repositories. |
| Check Railway | Identify the project and service. For SuperBot use its [deployment guide](https://github.com/menno420/superbot/blob/main/docs/operations/production-deployment.md). Compare the last successful revision and health for each service. |
| Work on shared tooling | [Substrate kit](docs/repos/substrate-kit/README.md) → [source](https://github.com/menno420/substrate-kit). Check the version actually adopted by the affected repository. |
| Use the laptop or switch agents | [Working together](docs/conventions/README.md). On Windows start at OneDrive Hub, check the relevant capability ledger and local claims. Cloud sessions must flag local unknowns. |
| Find the last session | [Fleet cards](.sessions/README.md) · [cross-repo activity](docs/activity/README.md) · [off-repo work](docs/activity/off-repo-log.md). Check Hub sessions locally for private laptop work. |
| Resolve a decision | [D decisions](docs/decisions.md) · [OD directives](docs/planning/2026-07-26-consolidation-program.md) · [Q references](docs/q-index.md) · [open owner actions](docs/owner-queue.md). |
| Start or finish a Fleet PR | [Claim, review and merge](docs/conventions/README.md) → [landing procedure](.claude/skills/session-close/SKILL.md). |
| Record a measured agent error | Put the dated finding in [docs/findings/](docs/findings/README.md). Promote a proven prevention to [traps](docs/traps.md) only after review. |
| Find another project or dependency | [Estate](docs/ESTATE.md) → [repository entries](docs/repos/README.md). For cross-repo work verify both owners, interface, rollout order and open work. Link the PRs. |

Finish your own approved work through review and merge when checks pass. Respect explicit holds and release restrictions. Summarize the result and any remaining blockers in chat.

## The story in 60 seconds — why this repo exists

The autonomous Projects program ended on 21 July 2026. Its seats, orders and schedules are history. Owner-directed sessions continue here. [D-0044](docs/decisions.md) defers replacing this hub. Improve the existing structure in small, tested steps.

## Full estate review — six steps

Use this deeper route for shared policy, estate planning or a proposed migration.

1. This README sets the boundary and route.
2. [Intent](docs/intent.md) explains what the owner values.
3. [Current state](docs/current-state.md) identifies today's responsibilities.
4. [Program NOW](docs/planning/2026-07-26-consolidation-program.md#current-step) sets priority. [Methods](docs/planning/2026-08-08-agent-operating-environment-roadmap.md#delivery-order) sets acceptance. The [August redirect](docs/planning/2026-08-30-fresh-start-redirect.md) is deferred.
5. [Fleet account](docs/fleet-account-2026-07-26.md) explains the old program. Read once for context.
6. [Owner reflection](docs/owner-reflection-2026-07-21.md) explains the emphasis on verification.

A reader should be able to name the owner, current task, authoritative source and next check. Record a wrong turn in the session card.

## Live map (TASK tier — read when the task touches them)

[Map](docs/MAP.md) · [Plan register](docs/planning/README.md) · [Owner feedback](docs/owner-comments/README.md) · [Capabilities](docs/CAPABILITIES.md) · [Claude adapter](.claude/CLAUDE.md) · [Codex hooks](.codex/hooks/README.md). Root [AGENTS.md](AGENTS.md) preserves a successor proposal. Verify what actually loaded.

## Historical map (RECORD tier)

[Closeout](docs/PROJECT-CLOSEOUT.md) · [roster](docs/roster.md) · [control](control/README.md) · [telemetry](telemetry/README.md) · [projects](projects/README.md) · [prompt exceptions](docs/prompts/README.md) · [August audit](docs/audits/2026-08-10-full-read/README.md). Check live sources before acting on dated material.
