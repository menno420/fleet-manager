# Planning — plans and launch records

> **Status:** `living-ledger`
>
> Index of `docs/planning/` — dated plans and launch/follow-up records. Each
> plan is a snapshot of its drafting moment: verify volatile claims (PR
> states, CI colors) at HEAD before acting (playbook R2). Each entry gets a
> link line below when it merges.

- **Belongs here:** what we intend to do, and why.
- **Not here:** what was found ([`findings/`](../findings/README.md)), an idea nobody has approved ([`ideas/`](../ideas/README.md)), or text to paste into a session ([`prompts/`](../prompts/README.md)).

## What to work on

1. [Current step and progress](2026-07-26-consolidation-program.md#current-step) — the only priority list.
2. [Development environment](2026-08-08-agent-operating-environment-roadmap.md#delivery-order) — sequence and acceptance.
3. [Owner queue](../owner-queue.md) — check holds before acting.

## Plan register

Disposition reviewed 28 December 2026. The [repository dispositions](2026-08-22-repo-dispositions.md) explain earlier choices. Recheck actual repositories before action. The [decision ledger](../decisions.md) records why the successor is deferred.

| Date | Doc | Scope |
|---|---|---|
| 2026-09-04 | [**The `estate` seed manifest**](2026-09-04-estate-seed-manifest.csv) | Deferred · [generated baseline](../findings/2026-09-04-estate-truth-baseline.md), use its generator |
| 2026-09-04 | [**The SuperBot rebuild — comparative review and successor plan**](2026-09-04-superbot-rebuild/00-README.md) | Deferred · use the live product backlog |
| 2026-09-01 | [**The `estate` structure proposal**](2026-09-01-estate-structure-proposal/README.md) | Deferred · keep placement tests and provenance |
| 2026-08-30 | [**Independent `estate` structure review**](2026-08-30-independent-estate-structure-review.md) | Retain · challenge the proposal before any restart |
| 2026-08-30 | [**The fresh-start redirect**](2026-08-30-fresh-start-redirect.md) | Deferred by [Decision 44](../decisions.md) · preserve the original reasons |
| 2026-08-29 | [**The initiative loop — design decided**](2026-08-29-initiative-loop-design.md) | Partial · retain measured feedback, respect the Move 1 hold |
| 2026-08-28 | [**Questions to write against — the owner intent sitting**](2026-08-28-owner-intent-questions.md) | Owner-paced · see [elicitation evidence](../findings/2026-08-28-owner-intent-elicitation.md) |
| 2026-08-28 | [**The OD-24 round's open questions — the discussion agenda**](2026-08-28-od24-round-open-questions.md) | Historical · consult the [answers](../findings/2026-08-28-od24-sitting-answers.md) first |
| 2026-08-21 | [**Game Community Bot — authoritative pre-repository plan**](2026-08-21-game-community-bot/README.md) | Historical design · Spider Bot has a specific remit under [decision 42](../decisions.md) |
| 2026-08-20 | [Railway keep-bot-only worklist](2026-08-20-railway-keep-bot-only-worklist.md) | Completed work history · verify service sources again |
| 2026-08-10 | [Repo navigation plan](2026-08-10-repo-navigation-plan.md) | Active method · test retrieval and placement |
| 2026-08-26 | [**The estate execution packets**](2026-08-26-estate-execution-packets.md) | Retain · reuse bounded work packets only after checking present needs |
| 2026-08-26 | [**The legibility plan**](2026-08-26-legibility-and-intent-plan.md) | Retain · test actual misunderstandings before adding rules |
| 2026-08-08 | [**The agent-operating-environment roadmap**](2026-08-08-agent-operating-environment-roadmap.md) | Active · delivery order and promotion tests |
| 2026-08-08 | [fleet-manager as the index — two-layer restructure](2026-08-08-fleet-manager-as-index.md) | Implemented in part · maintain entry summaries on material change |
| 2026-08-24 | [**Final EAP review mail — assembled draft**](2026-08-24-final-eap-email-draft.md) | Completed · preserve the checked draft at this path |
| 2026-07-26 | [Final EAP email — writing-session plan](2026-07-26-final-eap-email-plan.md) | Completed · sent 19 September |
| 2026-07-26 | [**The consolidation program**](2026-07-26-consolidation-program.md) | Active · sole priority and progress ledger |
| 2026-07-26 | [Fleet plan v2 — verification-led consolidation (SUPERSEDED)](2026-07-26-consolidation-plan-v2.md) | Superseded · preserve conformance before consolidation |
| 2026-07-26 | [CI consolidation](2026-07-26-ci-consolidation.md) | Retain · measure duplicate signals before proposing gate changes |
| 2026-07-26 | [Fleet consolidation plan (product topology) — v1, SUPERSEDED](2026-07-26-fleet-consolidation-plan.md) | Superseded · repository count is no longer a target |
| 2026-07-24 | [App plan — Life Admin platform / ShiftLife first](2026-07-24-app-plan-life-admin.md) | Separate personal project · no Fleet work scheduled |
| 2026-07-19 | [Session-card idea backlog (GENERATED)](idea-backlog.md) | Generated with `scripts/gen_idea_backlog.py`. Check cards for missed forms · use [ideas](../ideas/README.md) for new proposals |
| 2026-07-19 | [Next executable slices — night-shift idea groom](2026-07-19-next-slices.md) | Historical · autonomous program record |
| 2026-07-14 | [Fleet docs centralization plan](2026-07-14-central-docs-plan.md) | Historical · autonomous program record |
| 2026-07-12 | [Repo consolidation plan (phase B)](2026-07-12-repo-consolidation-plan.md) | Historical · autonomous program record |
| 2026-07-17 | [Overnight planning menu](overnight-menu-2026-07-17.md) | Historical · autonomous program record |
| 2026-07-11 | [ORDER 016 follow-ups](order-016-followups-2026-07-11.md) | Historical · autonomous program record |
| 2026-07-10 | [Gen-2 launch record](gen2-launch-record-2026-07-10.md) | Historical · autonomous program record |

## Provenance — the frozen superbot centralization seeds

The 2026-07-14 central-docs plan supersedes the two superbot planning docs
that seeded fm's mission and triage register (plan §1 Self-application).
They stay superbot-side as **frozen provenance seeds** (verified present at
superbot `3477594`, 2026-07-14), preserved as historical sources. The former inbox is closed:

- [superbot `docs/planning/fleet-centralization-plan-2026-07-11.md`](https://github.com/menno420/superbot/blob/34775943da081dd0a1dc7cf858efc0889726fcf6/docs/planning/fleet-centralization-plan-2026-07-11.md)
  — Option A custodian-primary (the owner decision that made fm the records
  custodian); seeded fm's P1–P3 toolchain.
- [superbot `docs/planning/fleet-review-2026-07-11.md`](https://github.com/menno420/superbot/blob/34775943da081dd0a1dc7cf858efc0889726fcf6/docs/planning/fleet-review-2026-07-11.md)
  — the 2026-07-11 fleet review; seeded fm's fleet-triage register.
