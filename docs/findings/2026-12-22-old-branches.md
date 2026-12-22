# Old branches in fleet-manager and superbot — merged, or holding something?

> **Status:** `reference` — measured 2026-12-22. Nothing was deleted. The owner's
> short version, with his answers, is [`owner/loose-ends-2026-12-22.md`](../../owner/loose-ends-2026-12-22.md).

**Method.** A branch counts as **merged** when all its commits are on `main`, when merging it would
change nothing, or when a merged pull request ends at exactly its last commit. Every other branch was
compared line by line with `main`, and its closed pull request was read. Check a branch's last commit
against this page before deleting it: if it moved, look again.

| | all branches except `main` | merged | not merged, nothing to keep | keep, or ask first |
|---|---|---|---|---|
| fleet-manager | 147 | 138 | 6 | 3 |
| superbot | 50 | 12 | 18 | 20 |

## Keep, or ask first

| repo | branch | what is on it |
|---|---|---|
| fleet-manager | `claude/final-eap-email-review-dqwfii` | open PR fm #1042 |
| fleet-manager | `ccr-2d6463d1-utxgjc` | open PR fm #1050, and the only source of a page that is online |
| fleet-manager | `codex/apk-delivery-recovery-2026-12-02` | open PR fm #1051 |
| superbot | `menno420-patch-2`, `-3`, `-3-1`, `-4`, `-5` | his own screenshot uploads, 91 files; 53 of them are nowhere on `main` as uploaded. The chosen ones were added separately, under new names |
| superbot | `staging/step8-control-plane-drafts` | drafts for `superbot-next`, marked "never merge into superbot". They go with that repository's future |
| superbot | `claude/focused-shannon-7wosdm` | one idea note he shared: web pages instead of long text for reviewing agent work. Copy it to `docs/ideas/` before deleting |
| superbot | 13 × `dependabot/…` | open PRs, parked on purpose |

## Not merged, nothing to keep

### fleet-manager

| branch | last commit | why it can go |
|---|---|---|
| `bot/roster-regen` | 2026-08-07 | the roster was retired at his word on 2026-08-07 (fm #808, closed) |
| `claude/fm-1221z-cycle` | 2026-07-21 | fm #419, closed as superseded; the facts were recorded again in the next cycle |
| `claude/kit-upgrade-eap-reconciliation-e9poz5` | 2026-08-10 | fm #838, closed; what was still useful was carried over (fm #839, #840, #842) |
| `merge-verify-2026-07-15` | 2026-07-15 | a five-line test page (fm #237, closed) |
| `owner/index-test` | 2026-08-31 | his own answers of 31 August are on `main`; only his "this is a test" line is not |
| `rescue/2026-07-14-precdocs-dirty-tree` | 2026-07-14 | a snapshot of an unsaved working folder; the new pages in it are on `main`, the rest are July versions of files rewritten since |

### superbot

| branch | last commit | why it can go |
|---|---|---|
| `claude/settings-reachability-guard` | 2026-06-23 | a session card that was opened and never filled |
| `claude/starboard-plan` | 2026-06-21 | all but five lines are on `main` |
| `claude/vigilant-lamport-uzj47y` | 2026-06-19 | the same ignore rule is on `main` in other words |
| `codex/create-dashboard-website-planning-document` | 2026-06-17 | sb #998, a report or fix that was closed; its last comment says why |
| `codex/create-unfinished-work-audit-report` | 2026-06-27 | sb #1509, a report or fix that was closed; its last comment says why |
| `codex/find-correctness/security-bugs-in-superbot` | 2026-07-11 | sb #2001, a report or fix that was closed; its last comment says why |
| `codex/generate-c3-tests-sub-report-in-markdown` | 2026-07-06 | sb #1754, a report or fix that was closed; its last comment says why |
| `codex/generate-daily-work-summary-report` | 2026-07-02 | sb #1654, a report or fix that was closed; its last comment says why |
| `codex/generate-scoped-sub-report-c5-games-deferral` | 2026-07-06 | sb #1752, a report or fix that was closed; its last comment says why |
| `codex/locate-documentation-for-services-and-caching-architecture` | 2026-07-10 | sb #1929, a report or fix that was closed; its last comment says why |
| `codex/perform-adversarial-review-and-report` | 2026-07-02 | sb #1655, a report or fix that was closed; its last comment says why |
| `codex/prepare-c1-scoped-report-with-source-map` | 2026-07-06 | sb #1758, a report or fix that was closed; its last comment says why |
| `codex/prepend-codex-preamble-and-embed-contracts` | 2026-07-06 | sb #1755, a report or fix that was closed; its last comment says why |
| `codex/prepend-codex-preamble-and-execute-scope-c4` | 2026-07-06 | sb #1753, a report or fix that was closed; its last comment says why |
| `codex/review-merged-pull-request-for-defects` | 2026-07-10 | sb #1928, a report or fix that was closed; its last comment says why |
| `docs/mining-phase2-forge-vault-home-skilltree` | 2026-06-15 | sb #888, closed: a thinner copy of a plan that exists |
| `docs/mining-pr-884-891-handoff-2026-06-15` | 2026-06-15 | sb #893, closed: built on an old copy |
| `test/permprobe-0708` | 2026-07-08 | its own message says "delete after" |

## Merged

<details><summary>fleet-manager: 138 branches, each with its last commit</summary>

```
claude/active-projects-overview-kiftou bea5e12142
claude/agent-autonomy-direction aa7f10ac6f
claude/agent-error-catalogue 72f1029efd
claude/agent-errors-audit-opkbxz 690c011a38
claude/agent-merge-policy b13cac6d17
claude/agent-surfaces-and-prompt-skills 1474213904
claude/anthropic-email-reply-xcr9jz 15df65d485
claude/anthropic-program-review-site-27w608 302ce7bdf6
claude/audits-fleet-preflight-review-gmzqtb bae469d640
claude/controller-app-android-apk-j7tv10 df934c5c0c
claude/couch-legend-design-arch-iwpo96 4731edada8
claude/couch-legend-life-story-stages-ki6psr af1190ef02
claude/couch-legend-milestone-b-w6vwex f977c22f14
claude/couch-legend-owner-answers-a9dpf8 5bb255cdce
claude/couch-legend-phase-b-a9dpf8 00193ae12a
claude/d2-fleet-manager-classify-2srczr 16248feccb
claude/d2-fleet-manager-truth-pass 80449eb852
claude/desktop-app-setup-cu3ivl 542468127f
claude/disposition-tally-fix f5b7dfd791
claude/eap-mail-owner-edits-2026-09-17 f92ff06e54
claude/email-draft-review-eweeef eb0528d01e
claude/estate-repo-dispositions-spa3i0 7103182ce4
claude/estate-truth-baseline-o80v8x c260b96522
claude/feet-manager-review-98g58q c540acb696
claude/final-eap-mail-draft-qnwbkl 2255bff6e9
claude/final-eap-mail-x2s9kx dbe00d31d5
claude/final-eap-review-mail-3iw41z 8aaeb514f2
claude/fix-capabilities-case-collision d4f111e1f8
claude/fleet-manager-audit-defects-668i5n f1aa6593d4
claude/fleet-manager-execution-plan-0hrov0 702e088737
claude/fleet-manager-full-audit-lty31q 5cd3360cd3
claude/fleet-manager-index-gq7lfw 31795a6c70
claude/fleet-manager-orientation-oh2tgz 4e507a201f
claude/fleet-manager-review-nkpno9 22c5c3b235
claude/fleet-manager-rules-enforcement-18o8t1 1a4240f978
claude/fleet-manager-substrate-kit-jejk7x 07cc49298a
claude/fleet-manager-verify-defects-cb6gxk 8fc0e8a102
claude/fleet-superbot-state-audit-24ra4p 4e5d3566a2
claude/fleet-wide-ultracode-review-q2sj7n 913ef8bc91
claude/fm-0042z-cycle 15b4b25252
claude/fm-03z-records e18e1503c3
claude/fm-05z-cycle 6df30a1921
claude/fm-06z-morning 3359091e3b
claude/fm-06z-snapshot 4d53bc3a86
claude/fm-0818z-cycle 04e7cb9878
claude/fm-10z-snapshot 52e6f603f0
claude/fm-1530z-cycle 6db2157c27
claude/fm-16z-cycle 76ee9144e5
claude/fm-22z-cycle ff9c6148d8
claude/fm-adopt-r30 414085db01
claude/fm-capabilities-linter 6c9189ee31
claude/fm-capability-heartbeat 7849434f85
claude/fm-claims-cleanup 2897bb3091
claude/fm-date-capability-walls-2026-07-18 5ed41c8b4b
claude/fm-declared-idle 99cbb6f4c6
claude/fm-doctrine-docs-sync-0718 413094303c
claude/fm-evening-groom a8e915d93e
claude/fm-fence-emitter bf5f0ee3b6
claude/fm-final-closer e547c17568
claude/fm-fleet-doctrine-sweep-record-0718 8ca379ef91
claude/fm-i8-provenance 7d842d9ed7
claude/fm-label-hygiene ceb9e36bd4
claude/fm-lane-liveness d7efbe6e24
claude/fm-liveness-ledger b246bc9bde
claude/fm-meta-restamp-v37-0718 e9784a129c
claude/fm-morning-0720 b4a684290e
claude/fm-morning-records d24fd18386
claude/fm-no-false-walls-guard-0718 6c1e4fb90e
claude/fm-owner-steps-revise-0718 0d5004b195
claude/fm-planning-groom 6159bf8954
claude/fm-r30-check 9d783cd8cc
claude/fm-regen-skip-detector fe02269642
claude/fm-routine-claims-fence 422e1ba12e
claude/fm-seat-close 1e7f7d98ab
claude/fm-snapshot-00z a1e5d34a6b
claude/fm-stallcatch-02z 4bb18e63fc
claude/fm-sweep-records-2026-07-18 852f65c16f
claude/fm-verify-routine-state 0ed956c6c1
claude/fm-volatile-drift 3d42aa2efc
claude/fm-wake-2026-07-18 be58d9ede1
claude/fm-wake-idle-detector bb068235f7
claude/fm-websites-custody-snapshot-0718 2c28fa6993
claude/foundation-verification-urlcm0 4bb4a6126f
claude/fresh-start-redirect-plan-wt26mt fa7d1569b7
claude/gba-bypass-s7-row e589dae068
claude/gemini-notebook-corpus-f7sa69 cedde4f031
claude/gemini-video-qa-gem-jehvhh 50a57b48cc
claude/grok-app-review-setup-qu2bz2 3b4c4f226c
claude/guard-fires-delta-0814 985e867f4f
claude/hub-sweep-record-2026-07-18 ca280cf75b
claude/intent-architecture-phase-2-ntsffd 177c762c55
claude/kit-upgrade-v1.20.1 2d04c9e79c
claude/model-slot-grammar 881a5cc0d4
claude/night-fleet-audit-eap-05bpzf cebbdc1e43
claude/night-fleet-eap-pr-review-pcssm0 5205f87d97
claude/owner-comments-contract 75128ba4e9
claude/owner-directed-docs-review-at1zb4 07ab2ee294
claude/owner-directed-docs-review-at1zb4-10 b91424c261
claude/owner-directed-docs-review-at1zb4-2 2f8a803315
claude/owner-directed-docs-review-at1zb4-3 6a8d637337
claude/owner-directed-docs-review-at1zb4-4 c986129bf8
claude/owner-directed-docs-review-at1zb4-5 588c0c8f89
claude/owner-directed-docs-review-at1zb4-6 4a548ceb75
claude/owner-directed-docs-review-at1zb4-7 cbc010b7e7
claude/owner-directed-docs-review-at1zb4-8 cd58db12d7
claude/owner-directed-docs-review-at1zb4-9 07374ababc
claude/practical-einstein-4vejc4 96751a1871
claude/project-status-next-steps-hlj7p3 8212720e37
claude/prompt-version-v3.8 8483e96ec5
claude/provider-capability-docs 0c91c8ab67
claude/provider-capability-reference-tz4fb1 2d003a898e
claude/provider-docs-accuracy-pass b11e98cda5
claude/railway-deployment-crash-p1070x c9384bc2ee
claude/railway-keep-bot-only-oxyxa3 ebc075bcfc
claude/repo-consolidation-plan-jl7z6x 2ed8647ff4
claude/repo-orientation-d0xo4c 1362d927cd
claude/restate-block-and-owner-direction-20260901 52b9eaa9f8
claude/seat-digest-regen-2026-07-18 57efff399c
claude/seed-couch-legend-substrate-26dssz 25c867f4b1
claude/session-card-pr-p8k89p 38768ada32
claude/session-close-2026-07-18-ender d3eeba2b2d
claude/spider-bot-ai-ops-sthix0 955333270f
claude/spider-bot-pr-review-bye9ni b38e64c5f8
claude/spider-swing-review-improve-h1wdiu 178cbc90dc
claude/spider-swing-systems-241lkq 4edefa19cc
claude/startup-prompt-identity-block f9dcb135d0
claude/substrate-kit-genesis-dig-rm9112 6b3369741c
claude/substrate-kit-od24-session2-kpqac8 9460aa3dce
claude/substrate-kit-od24-session3-yewhnj 97d543bc2a
claude/substrate-kit-od24-session4-95rqu8 24819a84fc
claude/substrate-kit-v1-21-0-rollout-p1t2u2 0d202540ed
claude/superbot-evidence-gap-kyum0x 12bd4a4722
claude/sweep-telemetry-0806 47dfdb27fc
claude/swingy-spider-play-submission-wno3nb 5a53f2fd51
claude/telemetry-delta-2026-08-29 fc92a2e01e
claude/ultracode-method-retro c7414bdbc4
claude/universal-continue-discoverable 413aa0a00c
claude/v1-21-0-phase-3-1pgmoi df837b3403
```

</details>

<details><summary>superbot: 12 branches, each with its last commit</summary>

```
codex/audit-lane-d-knowledge-platform 113c69008f
codex/audit-new-bot-capabilities-for-lane-e 0079e56b38
codex/create-community-economy-games-map-report 056b087211
codex/create-rebuild-discovery-markdown-report 39849de12b
codex/create-rebuild-discovery-markdown-report-3579ar 77a502a477
codex/map-ai-knowledge-data-tooling-for-rebuild 376d83cf33
codex/perform-a-repo-grounded-sanity-review 96556e1349
codex/review-rebuild-decision-logs-for-consistency ee529c9259
codex/review-repo-readiness-for-phase-a-stage-2 d1b278d3ff
codex/review-ultracode-outputs-for-rebuild-planning 0a0f20a918
codex/review-validation-strategy-for-rebuild-planning d80a423489
menno420-patch-1 513f7b9ae6
```

</details>
