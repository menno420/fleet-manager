# Deployed prompts — verbatim ledger

> **Status:** `living-ledger`

- **Belongs here:** text to paste into a session, exactly as it is sent.
- **Not here:** the reasoning behind it ([`planning/`](../planning/README.md) or [`findings/`](../findings/README.md)).

> **Live, added 2026-12-29:**
> [`2026-12-29-superbot-sonnet-game-wave.md`](2026-12-29-superbot-sonnet-game-wave.md) — four Sonnet
> session prompts for SuperBot's games, RPG feel and Dungeon Master, one of them multi-agent.
>
> **Added 2026-12-22, consumed the same day** by the session that landed sb #2504–#2507 and
> fm #1077–#1080:
> [`2026-12-22-superbot-and-repo-order-continuation.md`](2026-12-22-superbot-and-repo-order-continuation.md) —
> continuation prompt for the Claude session that improves SuperBot further (two known bugs, then
> guard tests) and makes both repositories easier to find your way in (true front doors, old files
> moved out of the way, one start page each).
>
> **Added 2026-12-21 (fifth), consumed the same day** by the session that landed sb #2501, #2502 and
> #2503:
> [`2026-12-21-superbot-live-test-3-fixes-continuation.md`](2026-12-21-superbot-live-test-3-fixes-continuation.md) —
> continuation prompt for the Claude session that fixes ChatGPT's third live test of SuperBot
> (after sb #2495–#2500): ticket transcript audience, #proof permission restore, uwulock off
> switch, then the configuration-consistency findings. The owner pastes ChatGPT's report with it.
>
> **Added 2026-12-21 (fourth), consumed the same day** by the session that landed sb #2495–#2500:
> [`2026-12-21-superbot-review-swearjar-uwulock-styles-continuation.md`](2026-12-21-superbot-review-swearjar-uwulock-styles-continuation.md) —
> continuation prompt for the Claude session that reviews live SuperBot after sb #2494, adds a
> swear jar, and extends uwulock to a whole-server lock and other speech styles (pirate, gangster).
>
> **Live, added 2026-12-21 (third):**
> [`2026-12-22-superbot-retest-chatgpt.md`](2026-12-22-superbot-retest-chatgpt.md) — ChatGPT
> re-check of SuperBot in the same 2026-12-21 server after sb #2489–#2492 (roles, settings and
> logging, AI labels and the paragon answer, counting / Word Chain / setup).
>
> **Added 2026-12-21 (second), consumed the same day** by the session that landed sb #2489–#2492:
> [`2026-12-22-superbot-retest-findings-continuation.md`](2026-12-22-superbot-retest-findings-continuation.md) —
> continuation prompt for the Claude session that fixes ChatGPT's 2026-12-21 re-test findings
> (roles first, then settings/logging).
>
> **Added 2026-12-21, consumed the same day** by ChatGPT's re-test:
> [`2026-12-21-superbot-retest-chatgpt.md`](2026-12-21-superbot-retest-chatgpt.md) — ChatGPT
> re-test of SuperBot in a fresh Discord server after sb #2482–#2488 (roles, settings
> findability, the fix re-check).
>
> **Eight files here are LIVE, not part of the historical ledger below.** A
> ninth was added 2026-09-04 and **consumed the same hour**:
> [`2026-09-04-spider-bot-ai-ops-continuation.md`](2026-09-04-spider-bot-ai-ops-continuation.md),
> the continuation prompt for the session that reviewed the built-but-unmerged
> spider-bot #3 — acted on at 18:32Z by a different session, and the PR merged
> at 18:42Z. Kept verbatim as the record, not live; do not paste it. The
> eighth, added the same day at the close of the Couch Legend long-form
> redesign (couch-legend #19):
> [`2026-09-04-couch-legend-phase-b-continuation.md`](2026-09-04-couch-legend-phase-b-continuation.md),
> the continuation prompt for the session that reviews what phase A landed and
> takes the redesign forward — phase B is the owner's feel pass and gates C
> and D, so the prompt branches on whether his verdict has arrived. The
> seventh, added 2026-09-03 after the review-site pass landed
> (websites #524): [`2026-09-03-review-site-walkthrough-chatgpt-work.md`](2026-09-03-review-site-walkthrough-chatgpt-work.md),
> the continuation prompt for a ChatGPT Work session on the owner's laptop
> that walks the live site through his Chrome extension and reports whether
> it is intuitive, works and looks as expected. The sixth, added 2026-09-02
> after the review sitting closed:
> [`2026-09-02-review-site-session.md`](2026-09-02-review-site-session.md),
> the continuation prompt for the session that improves the program-review
> site for Anthropic (navigation, explanation, examples including a
> Projects-overview mockup). The fifth, added at the close of the sitting:
> [`2026-09-02-eap-mail-session.md`](2026-09-02-eap-mail-session.md), the
> continuation prompt for the session that drafts the final EAP mail for the
> owner to read, edit and send (paste-ready; `continuation-prompt` skill
> shape). The fourth, added earlier the same day:
> [`2026-09-02-step-by-step-review-sitting.md`](2026-09-02-step-by-step-review-sitting.md),
> the continuation prompt for the owner's review sitting over what the
> 2026-09-02 sessions landed — consumed by that sitting (fm #1013).
> The original three:
> [`chatgpt-project-instructions.md`](chatgpt-project-instructions.md) — the
> standing Instructions for the owner's ChatGPT "Fleet Manager" project,
> rewritten 2026-08-10 —
> [`chatgpt-couch-legend-project-instructions.md`](chatgpt-couch-legend-project-instructions.md)
> — the same for his "Couch Legend" project, written 2026-08-21 — and
> [`2026-08-07-curious-research-external-review.md`](2026-08-07-curious-research-external-review.md),
> a usable owner deliverable. Everything else is the deployed seat-prompt
> record (gen-1 → v3.8) for the terminated seats.

> Verbatim record of every Custom Instructions block and startup/coordination
> prompt deployed to the fleet, 2026-07-09. These are the gen-1 texts — the
> gen-2 blueprint revises them; never edit history here, add dated successors.

## Index

| File | What it is | Deployed? |
|---|---|---|
| [`init-prompt-universal.md`](init-prompt-universal.md) | Per-project fleet-protocol init prompt (puts a Project on the coordination protocol) | ✅ fleet-wide |
| [`trading-lab.md`](trading-lab.md) | trading-strategy Custom Instructions + startup prompt | ✅ |
| [`codetool-arms.md`](codetool-arms.md) | The three identical-by-design model-arm Custom Instructions + startup (fable5 / opus4.8 / sonnet5) | ✅ ×3 |
| [`game-mining.md`](game-mining.md) | superbot-games mining-lane Custom Instructions + startup | ✅ |
| [`game-exploration.md`](game-exploration.md) | superbot-games exploration-lane Custom Instructions + startup | ✅ |
| [`universal-wakeup.md`](universal-wakeup.md) | Universal self-review / wake-up prompt (sent to all 10 lanes) | ✅ fleet-wide |
| [`external-campaign-metaprompt.md`](external-campaign-metaprompt.md) | ChatGPT prompt-creation meta-prompt for the external review campaign | ✅ (to ChatGPT) |
| [`venture-lab-draft.md`](venture-lab-draft.md) | venture-lab gen-2 founding Custom Instructions (**FINALIZED** 2026-07-09 from the gen-2 blueprint, paste-verbatim) | ❌ NOT YET DEPLOYED — launch click-list is one item in [`../owner-queue.md`](../owner-queue.md) |
| [`gen1-winddown-universal.md`](gen1-winddown-universal.md) | Universal gen-1 wind-down prompt (paste ×9 Projects) — each lane commits its succession package for its gen-2 relaunch (blueprint §4 natural-boundary migration) | ❌ NOT YET DEPLOYED — paste item in [`../owner-queue.md`](../owner-queue.md) |
| [`game-lab-founding.md`](game-lab-founding.md) | game-lab gen-2 founding Custom Instructions (two-track GBA venture: private pokeemerald mod + public Butano homebrew; **FINALIZED** 2026-07-09 night from the owner’s decision + the toolchain scout proof, paste-verbatim) | ❌ NOT YET DEPLOYED — launch click-list is one item in [`../owner-queue.md`](../owner-queue.md) |
| [`external-review-opus-2026-07-09.md`](external-review-opus-2026-07-09.md) | Independent doctrine-comparison review prompt (gen-2 vs. superbot original), owner-run in a normal Opus session | ✅ HANDED TO OWNER 2026-07-09, results pending |
| [`external-review-sonnet-2026-07-09.md`](external-review-sonnet-2026-07-09.md) | Independent wind-down claims audit prompt (succession packages vs. git evidence), owner-run in a normal Sonnet session | ✅ HANDED TO OWNER 2026-07-09, results pending |

## v3 (gen-2 blueprint) prompt drafts — dated successors, 2026-07-12

The v3 generation (provenance: research PRs #93/#95, problem census PRs #94/#96,
owner baseline 2026-07-11) lives under [`v3/`](v3/per-project/README.md), drafted
2026-07-12, **not yet deployed**:

- **Paste-ready starting prompts per seat (found/re-found any seat in one
  sitting):** [`v3/README.md`](v3/README.md) — per-seat file map + the
  ORDER 040 T1 kept/changed notes (added 2026-07-15).
- **Owner skim doc — what changed v3.4 → v3.5 → v3.6 (2026-07-13 night folds):**
  [`v3/CHANGES-v3.4-to-v3.5.md`](v3/CHANGES-v3.4-to-v3.5.md).

- **Universal artifacts:** [`v3/universal-startup.md`](v3/universal-startup.md)
  (artifact A), [`v3/custom-instructions-core.md`](v3/custom-instructions-core.md)
  (artifact C core), [`v3/session-ender.md`](v3/session-ender.md) (artifact D).
- **Per-seat files** (plan + status: [`v3/per-project/README.md`](v3/per-project/README.md)):
  [`fleet-manager-startup.md`](v3/per-project/fleet-manager-startup.md) ·
  [`fleet-manager-custom-instructions.md`](v3/per-project/fleet-manager-custom-instructions.md) ·
  [`superbot-startup.md`](v3/per-project/superbot-startup.md) ·
  [`superbot-custom-instructions.md`](v3/per-project/superbot-custom-instructions.md) ·
  [`websites-startup.md`](v3/per-project/websites-startup.md) ·
  [`websites-custom-instructions.md`](v3/per-project/websites-custom-instructions.md) ·
  [`self-improvement-startup.md`](v3/per-project/self-improvement-startup.md) ·
  [`self-improvement-custom-instructions.md`](v3/per-project/self-improvement-custom-instructions.md) ·
  [`superbot-world-startup.md`](v3/per-project/superbot-world-startup.md) ·
  [`superbot-world-custom-instructions.md`](v3/per-project/superbot-world-custom-instructions.md) ·
  [`game-lab-startup.md`](v3/per-project/game-lab-startup.md) ·
  [`game-lab-custom-instructions.md`](v3/per-project/game-lab-custom-instructions.md) ·
  [`ideas-lab-startup.md`](v3/per-project/ideas-lab-startup.md) ·
  [`ideas-lab-custom-instructions.md`](v3/per-project/ideas-lab-custom-instructions.md) ·
  [`venture-lab-startup.md`](v3/per-project/venture-lab-startup.md) ·
  [`venture-lab-custom-instructions.md`](v3/per-project/venture-lab-custom-instructions.md) ·
  [`curious-research-startup.md`](v3/per-project/curious-research-startup.md) ·
  [`curious-research-custom-instructions.md`](v3/per-project/curious-research-custom-instructions.md)
  (seat 9, added v3.6).
- **Owner baseline 2026-07-11** (verbatim owner-pasted deployed prompts the v3
  drafts inherit from — never edit their paste bodies):
  [`baseline-2026-07-11/game-lab.md`](baseline-2026-07-11/game-lab.md) ·
  [`baseline-2026-07-11/websites.md`](baseline-2026-07-11/websites.md).

## External prompts — handed to sessions outside the fleet

- [GPT deep-research prompt (2026-07-12)](external/2026-07-12-gpt-deep-research-prompt.md)
  — self-contained briefing + research mission for an external GPT
  deep-research session ("sol 5.6"): the system's architecture, the
  2026-07-10→12 story, the known-problem census, and the audit questions,
  compressed from the 2026-07-12 research corpus. Zero repo access assumed.

## Conventions this ledger records

- **Custom Instructions** blocks live in each claude.ai Project's settings
  (owner-pasted — agents cannot edit them; R16/R17 queue changes to the owner).
- **Startup prompts** are the first owner message that boots the lane.
- Model assignment is set in the Project UI, not in the prompt text.
- Related gen-1 revision work: [`../gen2-blueprint.md`](../gen2-blueprint.md)
  §2 lists what these texts lacked, from the fleet's own retros
  ([`../findings/retro-synthesis-2026-07-09.md`](../findings/retro-synthesis-2026-07-09.md)).
