# fleet-manager — the shipped log and the seat-era record

> **Status:** `historical`
>
> **What this is:** everything that was moved off
> [`current-state.md`](current-state.md) on **2026-08-22** under **OD-17**
> (*"cleaning up excessive repos and documentation… while still making it easy
> for an agent to understand work"*). It is the hub's **merged-work log** plus
> the **seat-era sections its own header already marked as preserved, not
> current**.
>
> **Why it moved.** `current-state.md` is the second file of the repository's
> three-file front door and its header states what it is for: it *"carries live
> hub state, not the program history."* It had grown to **6,212 words**, of
> which **4,383 were this merge log** — 70% of a mandatory read, describing work
> already merged. The boot read set sat at **7000 of 7000 words, zero headroom**,
> and the kit's own `orientation-headroom` advisory was firing. Cutting by tier
> rather than by volume ([`MAP.md`](MAP.md): CORE / TASK / RECORD) means this
> material leaves the read path and keeps its home.
>
> **Nothing was deleted.** The move was word-conserved and checked: 6,212 words
> of old content in — **853 retained**, **5,389 moved here**, the +30 residual
> being new pointer text. **853 is retained old content, not `current-state.md`'s
> final size**: with this trim notice, the pointers, and the four ledger rows
> backfilled the same day, that file measures **1,207** on the kit's word
> instrument (the one the orientation budget gates; `wc -w` reads lower, 1,167).
> Stating 853 as the final size was corrected on review. And the trim was tested
> rather than assumed — a fresh reader given only the three front-door files
> answered purpose, state and next step correctly from the trimmed version and
> reported no gaps, against a control arm on the untrimmed one:
> [`findings/2026-08-22-boot-trim-cold-read.md`](findings/2026-08-22-boot-trim-cold-read.md).
>
> **What this file is NOT.** It is not current state, not a next-action source,
> and not something a cold session must read. It is provenance — dated, and
> `RECORD` tier. For what is true now read
> [`current-state.md`](current-state.md); for what to do next read the
> [consolidation program](planning/2026-07-26-consolidation-program.md)'s NOW
> pointer.

## Recently shipped — the older entries (newest first)

These continue directly below the eight most recent entries, which stay in
`current-state.md`. Together the two lists are the complete log.

- **The chat-only residue of the audit session committed** (2026-08-11, fm #845):
  three things that existed nowhere in the tree. **`[D-0016]`** — the owner's
  directive that work is sized by what is properly done, never by pull-request
  count (*"It does not matter if it happens in 1 PR or 100"*) — the directive
  itself was nowhere in the tree, so every handoff had to re-carry it. **It also
  corrects the entry below**, which claimed *"no 1-PR limit exists anywhere in
  this repo"*: Codex refuted that on review from the same tree — two narrower,
  still-live rules do cap PR counts (`gen2-blueprint.md`'s max-one-*status*-PR,
  and the Copilot provider fact), and the grep that "proved" the universal missed
  one inside its own scope and never recursed into `docs/providers/`. The
  directive stands; the universal did not.
  **A measured status block on the audit's headline seven** at
  [findings.md](audits/2026-08-10-full-read/findings.md) — **7 closed, 0 open** (2026-08-22),
  each re-run against the tree rather than inferred from what a PR claimed, plus
  the anchor-drift warning and the command that derives it.
  And [the open-PR signal idea](ideas/consume-the-open-pr-signal-2026-08-11.md),
  which had been announced only inside a session card and a closed PR comment —
  both `RECORD` tier, where a commitment is read as history and never actioned.

- **fm #838's residue salvaged and the PR closed as superseded** (2026-08-10,
  fm #842; telemetry fm #841/#843/#844): boot file gained read-path entry
  **1b** (the roadmap was unreachable from the auto-loaded surface);
  `README.md` read 4 became the program **paired with** the roadmap. Codex 2
  rounds, 6/6 conceded. Detail: program §7 + the fm #842 card.

- **The audit's raw record persisted; Codex round 2 closed; the browsable-repo
  plan committed** (2026-08-10, fm #840): the per-file gists and full
  candidate→refuter adjudication now live at
  [`audits/2026-08-10-full-read/raw/`](audits/2026-08-10-full-read/README.md) —
  they existed only in the session container. Fingerprint headline corrected to
  **829/3 byte-exact** with the false clause retracted, duplicates merged
  (**101 defect / 205 harmless**), evidence commands made checkout-independent.
  **OD-15 recorded** (shiftlife not active — the owner statement the audit found
  missing from the tree) and the NOW pointer marked superseded pending
  `OQ-FM-D2-TARGET`. ~~Verified: **no 1-PR limit exists anywhere in this repo**.~~
  **Retracted 2026-08-11 (fm #845)** — the grep behind that sentence was narrower
  than the claim; see `[D-0016]` for what is actually true and what still caps PR
  counts.
  The owner's browsable-repo directive is designed in
  [the navigation plan](planning/2026-08-10-repo-navigation-plan.md) — mandatory
  reading order, tier labels, per-area "you are here" contract — execution
  following in its §4 order.

- **Every tracked file read, with the coverage proved rather than claimed**
  (2026-08-10, fm #839): [the full-read audit](audits/2026-08-10-full-read/README.md)
  — all **833** tracked files, ledger built from what 57 read agents *returned*
  (line count plus first and last non-empty line per path, each recomputed from the
  tree), **0 fingerprint mismatches, 0 unclaimed**. 345 findings raised, each handed
  to an independent refuter told to default to refuted: **322 survived · 23 refuted ·
  0 unadjudicated** — final split after the fm #840 corrections above: **101
  defect / 205 stale-but-harmless / 16 merged**, byte-exact fingerprints **829/3**
  (this sentence originally carried the pre-correction totals; superseded in
  place rather than left to disagree with the entry above).
  [findings.md](audits/2026-08-10-full-read/findings.md) leads with the seven that
  cost the most. Of the two reported-fixed defects the audit found still live,
  **the D2-repo-order defect is now CLOSED** (OD-15 + the superseded NOW pointer,
  fm #840 — only the choice of next repository remains open at
  `OQ-FM-D2-TARGET`); **"Tier 1 filled" remains live** at `current-state.md:390`,
  which summarises the *superseded* half of the design doc it links. The shared
  mechanism:
  **an appended correction does not retract what it corrects** — `CAPABILITIES.md`
  lists three walls at `:125` that the same file refutes at `:775`/`:888`, and the
  gate reports them only as *stale*. This session read and reported; the edit pass is
  the owner's call.

- **fleet-manager's D2 truth pass makes the no-boot-file front door truthful**
  (2026-08-10, fm #837): exactly [the root README](../README.md), this living
  ledger, and the [consolidation program](planning/2026-07-26-consolidation-program.md)
  now state purpose, live operating era, and next action. Dated snapshots carry
  historical banners; mixed-era records declare the boundary instead of being
  rewritten. The cold failure, every hunt it caused, and the repaired-route
  proof are recorded in
  [the D2 finding](findings/2026-08-10-fleet-manager-cold-read.md). E1 remains
  owner-reserved; D2's next-repo target is owner-pending (OD-15 superseded shiftlife).

- **The owner's intent, asked and recorded — and two standing directives changed
  by his answers** (2026-08-08): [intent.md](intent.md) — fleet-manager's durable
  intent surface, the first instance of the roadmap's § 4.6 invariant. Purpose
  (**router and records home**; the primary reader is the next *agent*, not the
  owner), the three success criteria he actually picked, the non-goals, the
  decision heuristics, and **who does what across Claude / ChatGPT / Gemini /
  Grok / Codex** — a roster nothing in this repo had recorded. His words are
  labelled `OWNER` and quoted; every inference is labelled `DERIVED` and kept
  separate. **It was produced by asking, not by deriving from the decision
  record, and that is the finding:** 21 questions, **20 of them unanswered** by
  the corpus (the purpose question was partially answered — two records already
  called this repo *"hub + records custodian"*; the reader, the boundary and any
  success criterion were absent), and **two answers amended standing directives**
  — `OD-3`
  (archive-never-delete → cleanup of spent docs and repos is wanted, with a
  stated reason) and `OD-6` (*"pace: slow"* → **one thing at a time, finished
  properly**, which he says is what he meant all along). New: **`OD-13`** —
  method and enforcement work, plus settling the multi-provider agent mix, comes
  **before** high-value product work; **`OD-14`** — intent is what a plan gets
  checked against. Also corrected, in the boot file and
  [owner-profile.md](owner-profile.md): *"his attention is the scarcest
  resource"* was doing the wrong work — *"I'd rather have an agent ask me
  something so I can clarify than that they misunderstand the goal."* **Ask
  immediately, keep working, stop only when genuinely blocked.**

- **The agent operating environment — the three-phase roadmap, and Phase 1 built**
  (2026-08-08):
  [planning/2026-08-08-agent-operating-environment-roadmap.md](planning/2026-08-08-agent-operating-environment-roadmap.md)
  — the owner's architecture review, recorded: the goal is a **provider-aware,
  model-portable** environment where any capable agent starts from an imperfect
  message and reconstructs the intended outcome, because **the bottleneck is
  upstream of code** (understanding intent, retrieving intent that already
  exists, selecting the procedure, carrying intent through to review). *"Model-
  independent" was the original phrasing and is retired* — the reasoning and the
  method must transfer, execution capability need not be equalised, and a
  Claude-specific dependency is fine **when declared**. Phase 2 specifies the
  **intent map** (EXPLICIT / ESTABLISHED / DERIVED / OPEN — never collapsed into
  one paragraph), LOW/MEDIUM/**HIGH** ambiguity with *no silent resolution of
  HIGH*, the `RESOLVED` / `NEEDS OWNER` seam before planning, **ephemeral maps
  kept separate from durable intent**, and the invariant that every active repo
  has *one discoverable canonical intent source* — not necessarily a file named
  `intent.md`. Phase 3: `/documentation`, hook moments as INTENT/ACTION/CLAIM,
  kit inheritance instead of copying, structured traps, review tracing back to
  intent, the procedure registry, and the external workspace topology (Drive =
  persistent **non-code supporting material**; the mapping is optional and
  many-to-many, never 1:1 per repo).
  **Phase 1 shipped here:** the boot file corrected at **net-zero words** (−31,
  paying for four additions by cutting what the doc-routing hook already delivers
  at the action moment), `session-close` finally carrying the **Layer 2 handoff
  step** two committed docs had promised it, one prompt route under a written
  admission bar (replayed against **12 real owner utterances — 0 false fires**),
  and the seat-era routers — `NEXT-TASKS`, `RESUME`, `reading-path`,
  `PROJECT-CLOSEOUT` §5, `AGENT_ORIENTATION`, `MISSION` — now stating which era
  they describe instead of reading as current instructions. Also corrected: a
  check-exceptions entry that had been suppressing one decision-stamp finding
  under a *different* decision's rationale (caught by Codex on this PR, verified
  against `apply_allowlist`'s exact path+kind matching before acting — and
  demonstrated again minutes later, when naming those ids in prose here moved the
  finding's path and unmatched the entry), plus `preflight.py` reporting a red
  against the leg that had *passed*.

  **Phase 2's first slice shipped 2026-08-09 (fm #830).** The intent map runs
  inside [`../.claude/skills/intake/SKILL.md`](../.claude/skills/intake/SKILL.md)
  rather than as a new skill — it already owned this moment and is already in the
  boot file's task→skill table, so the mechanism inherits a working trigger
  instead of needing a new prompt route. Its *"FULLER PICTURE (short prose)"* is
  gone, replaced by **EXPLICIT / ESTABLISHED / DERIVED / OPEN kept separate** plus
  GOAL / NON-GOALS / SUCCESS, with ESTABLISHED as a *retrieval* step, the
  LOW/MEDIUM/HIGH classes, a categorical `INTENT STATUS` (no score, no question
  budget), and the ephemeral-vs-durable split. Walked through **ten owner asks as
  the record preserved them — none of them raw**: nine are fragments *quoted and
  segmented by an agent*, the tenth is a correction rather than the message that
  caused the error —
  [findings/2026-08-09-intent-map-replay.md](findings/2026-08-09-intent-map-replay.md)
  — **0 clean catches · 1 partial · 1 correction-handled · 1 HIGH surfaced · 7
  correct silences · 0 false alarms.** **That is an author walkthrough, not the
  § 4.8 test**, which requires a *fresh* agent to score the maps; the test's
  producer half ran 2026-08-12 (fm #851) and its fresh-scorer half 2026-08-13
  (fm #852 — both entries above); Codex established on fm #830 that disclosing
  the bias does not substitute for it. **The partial is the result that matters** — in the
  one ask that went wrong, intent was already understood correctly and lost
  downstream anyway, so an intent map does not protect intent past itself. Also
  worth carrying: the estate's clearest misread (`Pace: slow.`) **cannot be
  replayed at all**, because the owner message that produced it was never
  preserved — the compression destroyed the evidence needed to audit it.
- **The kit is at v1.20.2, and seven defects in it are written up for the
  v1.21.0 session** (2026-08-09, fm #833):
  [findings/2026-08-09-substrate-kit-defects.md](findings/2026-08-09-substrate-kit-defects.md)
  — sites, line numbers, reproductions and a committed A/B harness. **No
  released kit carries `ADVISORY_CENSUS`**; it sits under `## [Unreleased]` on
  substrate-kit `main`, so the owner ruled **"both, in order"** — v1.20.2
  adopted here, v1.21.0 cut in a dedicated session. **Every one but the `SKILLS-index`
  template defect is in the kit's own false-wall scanner**, which `substrate-gate`
  runs as a required check. Independent fm #835 review corrected the age and
  coverage claims: **five behaviours are new in v1.20.2** (defects 1, 2, 4, 6,
  7), **two are long-standing** (3, 5), and the old A/B command itself exercised
  only four defect rows. The harness now runs all seven. Defect 2's old red was
  also right for the wrong reason — v1.20.1 rejects the valid quote-only control
  — so its line-level regression does not prove occurrence-level attachment.
  **Two holes were fleet-manager's own, not only the kit's.** fm #835 fixes the
  `does not reproduce because …` negation-scope hole with a clause-boundary
  regression test; the second-assertion-after-a-quote hole remains explicitly
  recorded. Full claim → command → verdict record:
  [findings/2026-08-09-independent-guard-review.md](findings/2026-08-09-independent-guard-review.md).
  **Independently verified in fm #836** — gates `0/0/0/0/0`, the fix reproduces
  against both checker versions, and the negation lookback is now *provably*
  one-directional: it can only flag more, measured as **0 monotonicity
  violations across 88,923 markdown lines**. A 24-case battery aimed at #835's
  unreviewed final commit scores it **23/24** against the old checker's 9/24;
  the one residual is a bounded over-exemption, recorded not patched:
  [findings/2026-08-10-fm835-verification.md](findings/2026-08-10-fm835-verification.md).
  The upgrade also **silently dropped the gate's
  `repo checkers` step**; it is re-applied and every kit upgrade must re-apply
  it until the durable fix lands ([SKILLS-local.md](SKILLS-local.md) §
  "Generated-file corrections to re-apply").
- **The trigger-deletion guard is exact on the tool name and advisory on command
  text; fm #835 independently reran and extended it** (2026-08-09, fm #834 →
  #835). The untouched suite passed **52/52**, but did not cover
  `requests.request('DELETE', …)`, JavaScript `method: 'DELETE'`, `eval` /
  `source` heredoc execution, or the warning text that contradicted D-0015 by
  recommending a PR-CI self-wake. Codex landing review then caught a causal
  `since` gap in the local false-wall fix and an `eval|source` filename false
  positive in inert heredocs; both reproduced and were pinned. Re-review then
  found variable-whitespace / causal-`as` / direct-`given that` attachment cases
  and valid shell prefixes on heredoc executors; all four reproduced and were
  pinned. The final allowed re-review found path-qualified interpreters,
  modifiers before `given that`, negated complement `as`, and paired
  parenthetical commas; all four reproduced and were dispositioned after the
  review-loop cap. The corrected trigger suite passes **69/69**. A
  data-flow form such as a shell variable holding `DELETE` remains outside the
  regex by design; that leg warns rather than denies, while
  `mcp__*__delete_trigger` remains an exact denial. The same review corrected
  stale claims about subscription events, in-flight trigger cancellation, API
  warning deduplication, and the README's duplicated suite count.
- **The EAP correspondence is a committed record, verified against the mailbox**
  (2026-08-09, fm #833):
  [findings/2026-08-09-eap-correspondence-record.md](findings/2026-08-09-eap-correspondence-record.md)
  — the evidence base for step **E1**, linked from its plan's § 2. Four direct
  questions **never answered** against a 205-character reply; **two verbatim
  promises** of a final review; **no vendor agenda ever arrived**, so the mail's
  content is entirely the owner's call.
- **Thirteen errors scored against "could a machine have caught this at the
  moment?" — and three hooks built from the answer** (2026-08-09, fm #831):
  [findings/2026-08-09-error-to-mechanism.md](findings/2026-08-09-error-to-mechanism.md)
  — the owner's follow-on to fm #830's error ledger, after he read it and drew
  the right conclusion: *"nearly all of them have been caught without my
  attention, so this is already a good example of the system working."* Of the
  thirteen: **4 already had a mechanism watching · 2 built here · 3 became a
  skill step · 2 buildable and deliberately not built · 1 has no decidable
  moment · 1 open design question** (propagation — *not* un-mechanizable, which
  is what this line said until the anchor family was checked). The new hook is
  [`.claude/hooks/change_guard.py`](../.claude/hooks/change_guard.py) — kit-named
  skill amendments (which the upgrade reverts), broken markdown tables, and
  verbatim un-propagated edits — and it is **the estate's first `PostToolUse`
  hook**, closing a structural gap: nothing could previously say *"that worked,
  and here is what it implies."* **Its third check fails the case it was built
  for and says so** — both real propagation failures were paraphrases, replayed
  from git, both silent — which is the file's most useful result: *a mechanism
  that has not been run against the error it was built for is a hypothesis.*
- **Why the rules don't bind — the session's own errors, counted, and three
  injection mechanisms** (2026-08-08):
  [findings/2026-08-08-why-rules-dont-bind.md](findings/2026-08-08-why-rules-dont-bind.md)
  — owner-directed root-cause review of the index-restructure session. **16
  incidents; catchers: owner 5 · Stop-hook 4 · gate 1 · CI 2 · own tests 2 ·
  after-the-fact 2 · documentation 0** (vs 116 committed statements of the verify-first rule). One
  root: rules bind at the moment of action only if they *arrive* there — so the
  fix is injection, not more prose. Shipped: `scripts/preflight.py` (the
  ORDER-018 local↔CI parity list, finally planted — today's CI-only red now
  reds locally), a **closed-vocabulary check** in `read_before_write.py`
  (badges + task classes, parsed live from the gate's own source), and
  [`.claude/hooks/git_state_guard.py`](../.claude/hooks/git_state_guard.py)
  (squash-stacked branches · force-push tree comparison · `reset --hard`
  dirty-tree listing — all three fired live during their own build). Residue
  stated, not hidden: momentum-over-evidence and composed glosses have no
  mechanical catcher and stay with the Stop hook and the owner.

- **Layer 2 exists — one folder, built to be judged before it is copied** (2026-08-08):
  [repos/spider-swing/](repos/spider-swing/README.md) — the first per-repo folder, and
  the reference shape for the rest. `README.md` is the standalone entry and carries the
  **thread blocks** (core feel & difficulty · Play release · run evidence, closed · art
  pipeline, paused); depth in `capabilities.md`, `records.md` and a proposed
  `working-here.md`. `current-state.md` and `goals.md` were **deferred with their reasons
  recorded** — the threads already are the current state, and a third copy of an objective
  is a third thing to keep in sync. Structure and honest coverage:
  [repos/README.md](repos/README.md); the two owner-stated acceptance tests and what they
  actually returned: [repos/ACCEPTANCE-TESTS.md](repos/ACCEPTANCE-TESTS.md).
  **Stopped deliberately at one folder** — a wrong shape copied five times is expensive
  and shown once is free. Also: `route_docs.py` now runs on `UserPromptSubmit`, so naming
  a repo pulls its README in before the work starts (payload key **verified from the
  shipped binary**, not assumed); `docs/SKILLS-local.md` gained a **27-skill roster**
  after two installed skills turned out to be in no index at all; and `@codex` reached the
  boot file, where it had appeared **zero** times.
- **fleet-manager as the index — the two-layer restructure, designed** (2026-08-08):
  [planning/2026-08-08-fleet-manager-as-index.md](planning/2026-08-08-fleet-manager-as-index.md)
  — owner-live design decisions for the next build session. Layer 1 (general, light) +
  Layer 2 (`docs/repos/<name>/`, one folder per repo, `README.md` as the standalone
  entry). Tier 1 filled: spider-swing · superbot+superbot-next · substrate-kit ·
  venture-lab; the rest stubbed. Each folder is a **handoff, not an encyclopedia** —
  thread-scoped, dated, pointers with one line of context. Maintained by a
  `session-close` step with an explicit null, **deliberately not a gate**. Two
  owner-stated acceptance tests, and two measured Layer-1 gaps: `SKILLS-local.md`
  covers 13 of 27 skills, and `@codex` is absent from the boot file.
- **The owner-review Stop hook — the measured mechanism, built and live** (2026-08-07):
  [`.claude/hooks/owner_review.py`](../.claude/hooks/owner_review.py) — run 4's untried
  path made real: the hook runs the review *itself* (transcript → owner-stand-in reviewer
  on Vertex → questions as the block reason), zero agent initiative, fail-open on every
  path, the `NO QUESTIONS` null a normal outcome. First live chain test re-caught the
  previous day's rulesets false wall from a cold synthetic reproduction (*"did you try
  the classic Branch Protection API?"*). This repo only, per the no-fleet-rollout
  decision; telemetry at `/tmp/claude-owner-review/log.jsonl`; design record:
  [findings/2026-08-06-provenance-mechanism-measured.md](findings/2026-08-06-provenance-mechanism-measured.md).
- **What the substrate caught, and what only the owner could — one session, counted**
  (2026-08-07): [findings/2026-08-07-what-the-substrate-caught.md](findings/2026-08-07-what-the-substrate-caught.md)
  — the owner's claim that the enforcing checks exist so he does not have to correct every
  session, turned into an enumerated number. **11 instrument catches to 1 owner catch** — and
  the one he caught is the one no gate could have: *"you did not wait long enough"* has no
  checker. Confirms
  [findings/2026-08-05-foundation-continuation.md](findings/2026-08-05-foundation-continuation.md)
  § 2 with a ratio: this estate instruments execution, not judgement. Also measures the
  gates' ceiling — **four wrong numbers passed every checker in the repo**, because a
  checker validates form and all four were well-formed; only adversarial review caught them.

- **The roster is RETIRED** (2026-08-07, owner directive — *"Yes retire the roster, I don't
  need it"*). Both `roster-regen.yml` cron lines and `roster-freshness.yml`'s `pull_request`
  trigger are removed; both keep `workflow_dispatch` and neither file is deleted (OD-3).
  [roster.md](roster.md) is era-bannered `historical` with its purpose preserved, PR #808 is
  closed, `OQ-FM-APPARATUS-SIZING` is resolved and `OQ-FM-ROSTER-READ-PAT` is mooted.
  **It had also deadlocked**, which is the part worth carrying: the regen opened its PR with
  `github.token`, GitHub suppresses workflow runs for that actor, so `substrate-gate` never
  reported on a branch whose base *requires* it — 18 consecutive failed runs and a permanently
  unmergeable PR. The workflow's own header knew the token behaviour and compensated by parking
  the PR for *"the next manager wake"*. That wake was the fleet, which closed 07-21: a design
  that degraded gracefully then failed permanently. **Same root cause hit `curious-research`**,
  where auto-merge landing PRs as `GITHUB_TOKEN` meant the site silently stopped publishing —
  fixed there without a new credential, because a merge attributed to a real user is not
  suppressed.

- **External-review prompt for `curious-research`** (2026-08-07):
  [prompts/2026-08-07-curious-research-external-review.md](prompts/2026-08-07-curious-research-external-review.md)
  — paste-ready, for the owner's plan to have ChatGPT and Grok review the gift repo. Exists
  because that plan has a **measured** failure mode: an unframed reviewer endorses whatever it
  is shown ([findings/2026-08-06-provenance-mechanism-measured.md](findings/2026-08-06-provenance-mechanism-measured.md)).
  Two parts — a comprehension test that must run **unprimed**, then a gap hunt after the reader
  is described — plus the `[survived]`/`[conceded]`/`[partial]` disposition format from
  [conventions/adversarial-review.md](conventions/adversarial-review.md).

- **curious-research handed over — the seat is gone and the repo moved on** (2026-08-07):
  [findings/2026-08-07-curious-research-handover.md](findings/2026-08-07-curious-research-handover.md)
  — the gift repo shed all substrate-kit machinery (−41,399 lines), kept `substrate-gate`
  as a required name over new contents, and gained a live website. **Its registry entry
  in `projects/curious-research/` is now stale** (badged `historical`; the generated
  prompt copies belong to consolidation step D4). Carries two ledger-worthy findings —
  a workflow token cannot *create* a GitHub Pages site, and merges there fired no
  push-triggered workflow runs — plus a correction pattern worth reading: **two inferences
  stated as fact, both flattering the asserting party.**
- **S3 — fleet-triage staleness flagger** (fm #299, `2126344`): `scripts/check_fleet_triage_staleness.py` — advisory re-verify prompt for register rows whose evidence pin (freshest of in-row date / register seed / dated sweep-note naming the repo) has aged past the window; excludes frozen-by-design verdicts. **Completes the S3/S5/S9 advisory-checker trio.**
- **S9 — CAPABILITIES wall-age flagger** (fm #296, `53cc540`): `scripts/check_capabilities_wall_age.py` — flags `docs/CAPABILITIES.md` "verified wall" findings older than N days so a lifted wall (e.g. a classifier change) doesn't stay recorded as permanent.
- **Anthropic email pack — capability self-knowledge section** (fm #295, `2ca6b3d`): new [anthropic-email-pack.md](anthropic-email-pack.md) — paste-ready follow-up email folding in the four routines-platform bugs (runs not inspectable · Runs/Routines panel disagreement · arming seat-inconsistency · model attribution), for the existing Gmail EAP thread.
- **S5 — docs link-drift checker** (fm #293, `ddf9136`): `scripts/check_docs_links.py` — resolves every intra-repo markdown link in `docs/` + `control/README.md` and reports dead targets.
- **Wake-chain record correction** (fm #294, `17684c4`): recorded that agent-side scheduling works and the failsafe is armed — the earlier "self-scheduling wall" was a Bash-path + nondeterministic-classifier artifact, not a hard wall.
- **Overnight oversight — liveness sweep + idea routing** (fm #298, `043c33a`): a verified fleet-triage liveness sweep + new [idea-routing-2026-07-18.md](archive/idea-routing-2026-07-18.md) (Ideas-Lab candidates A–H → target lanes/first-slices, owner-only residue tracked as `OQ-IDEA-ROUTING-OWNER-ONLY`), every per-repo claim re-verified live against GitHub.
- [Owner steps — fleet-wide (2026-07-18)](archive/owner-steps-2026-07-18.md) — the current consolidated, payoff-ordered, one-sitting-batched list of every open owner-only step across the fleet (supersedes the 07-17 list; resolved items moved to its Appendix).
- [Owner actions — fleet-wide (2026-07-17)](archive/owner-actions-2026-07-17.md) — verified, paste-ready list of every owner action across the fleet (merges, ready-flips, decisions, veto menus), checked live against GitHub.
- [Overnight planning menu (2026-07-17)](planning/overnight-menu-2026-07-17.md) — 25 veto-ready fleet-manager seat proposals (overnight run 2026-07-16).
- **Project recreation runbook** (fm #271, `claude/recreation-runbook-0716`,
  2026-07-16): [project-recreation-runbook.md](project-recreation-runbook.md) —
  per-project closeout, per-seat recreation, A/B-test, and orphan-sweep procedure.
- **Fleet-wide PR-landing audit** (fm #265, `claude/pr-audit-0716`,
  2026-07-16): [Fleet-wide PR-landing audit (2026-07-16)](archive/pr-landing-audit-2026-07-16.md)
  — point-in-time read-only snapshot of PR auto-landing across all 19 fleet
  repos (companion to fm ORDER 048): 19/19 repos have a working landing
  workflow at HEAD; ~250 of ~259 48h merges landed automatically (merge order
  = per-PR CI-completion time, not a queue); only 2 PRs genuinely stuck
  (websites #359 auto-merge-not-armed, pokemon-mod-lab #87 conflict);
  ~13 deliberate drafts (classifier-denial parks) are the main "why won't
  this merge" bucket, several green-and-ready for one owner ready-click.
- **Registry v3.5 synthesis verified complete + paste-ready per-seat prompt
  index** (fm #248, `claude/registry-v3-5-synthesis`, 2026-07-15): ORDER 040
  TASK 1 closed by verification — the v3.5 generation shipped 2026-07-13
  (stage-1 PR #151 = v3.5; stage-2 = v3.6 per the registry bump rule) and
  this pass confirmed all folds present in the shipped v3.6 bodies (drift
  checks 9/9 clean, registry copies 27/27 in sync, no body drift → no bump).
  New owner-facing index:
  [Paste-ready starting prompts per seat](prompts/v3/README.md) — per-seat
  file map + kept/changed notes, so any seat can be re-founded in one paste.
- **Merge-on-green rollout verification** (fm #233,
  `claude/merge-on-green-verify-0715`, 2026-07-15):
  [Merge-on-green rollout verification (2026-07-15)](findings/merge-on-green-rollout-verification-2026-07-15.md)
  — 19-repo sweep: 13 proven / 5 installer-PR-open / 1 missing; today's
  rollout wave landed nothing on any main (all five installer PRs
  self-parked owner-merge-only); fm #227 gone conflict-dirty (A#63 amended).
- **Seat close-out project audit** (fm #189, `claude/eap-project-audit`,
  2026-07-14): [project audit (2026-07-14)](audits/eap-project-audit-2026-07-14.md)
  — measured seat audit (merge friction, scheduling, ceremony, self-fixes,
  top-5 pains with paste-ready Anthropic asks); deltas the
  [retrospective](eap-retrospective.md).
- **ORDER 045 final-night fleet sweep** (fm #178, merged
  2026-07-13T22:07:14Z):
  [final-night worklists (2026-07-13)](archive/eap-final-night-worklists-2026-07-13.md)
  — per-seat night worklists + ORDER 045 landed in `control/inbox.md`.
- **Prompt-architecture research slice** (fm #95, merged
  2026-07-12T01:56:29Z): `docs/research/2026-07-12-prompt-architecture.md`
  (requirements spec for the v3 prompt set).
- **Fleet review docs** (fm #181, `claude/central-docs-review`,
  2026-07-13/14): the owner-directed 19-repo review's four deliverables —
  [central docs plan](planning/2026-07-14-central-docs-plan.md) ·
  [fleet inconsistency ledger (2026-07-13)](fleet-inconsistencies-2026-07-13.md) ·
  [program story](eap-story.md) ·
  [program retrospective](eap-retrospective.md).
- **P3 — coverage + index** (fm #86): heartbeat sub-rows · evidence index ·
  real hub row (superbot #2003 → `c18a9c3`) · this ledger + project index
  filled · fleet-triage register ported · `gen_roster.py` graduated · queue
  curation sweep (8 flags → clean).
- **P2 — queue generation** (fm #85 → `70c9520`): candidate feed ·
  `check_owner_queue.py` · `OQ-` slug migration.
- **P1 — freshness** (fm #81–#84 → `ef45ccb`/`7fc9d18`/`2d315ab`/`ad8659a`):
  committed triggers snapshot · headless regen cron (PR-landing path, GH013
  ruleset + Actions-PR-permission walls recorded honestly) ·
  `check_roster_freshness.py`; first machine-merged regen = gen #7
  (`ad8659a`).
- **Roster generations #1–#9** (hand → mechanized): `docs/roster.md` history
  in git; superseded superbot `docs/eap/fleet-manifest.md` on 2026-07-11.

## Historical seat-era baseline — preserved, not current

> **Relocated 2026-08-22 — this marker was rewritten for the archive layout.**
> In `current-state.md` it read *"the sections below through Recently shipped …
> must not override the live state above"*, which no longer resolves: the
> shipped log now sits **above** this block, and the live state is in a
> different file entirely. What it means here: everything in this file — this
> seat-era baseline and the shipped log alike — is provenance. It explains how
> the hub got here and **must not override**
> [`current-state.md`](current-state.md), which is the live state.

### What this repo was

The fleet's **records custodian** (Option A, custodian-primary — owner
decision 2026-07-11, superbot
`docs/archive/planning/fleet-centralization-plan-2026-07-11.md` §1): records-custody
is the CI-enforced primary mission; the `control/` ORDER-relay is the retained
secondary delivery arm. Canonical here: the generated roster, the owner
queue (+ generated candidate feed), the cross-repo evidence index, the
fleet-triage register, capabilities, environments. Each lane repo stays
canonical for its own internal state — this repo links, never copies.

### Seat-era stability baseline

> **The fleet-management seat is live and the autonomous loop runs.** The
> custodian toolchain below is the working baseline. The heavier roster/telemetry
> autogen is under a **sizing review** (NEXT-TASKS.md item 3 — the fleet is
> smaller now, so the self-poll roster/relay loop may be over-built); the
> `merge-on-green.yml` backstop lander and the advisory stdlib checkers are the
> recommended keepers.

The custodian toolchain shipped by the centralization plan P1→P3 (all
2026-07-11) is the accepted baseline:

- **Roster**: `docs/roster.md`, machine-generated by `scripts/gen_roster.py`
  (**graduated VERIFIED** — 3 logged ground-truth runs; kill-switch header
  kept). Headless regen cron `40 */2 * * *`
  (`.github/workflows/roster-regen.yml`) from the committed
  `telemetry/triggers-snapshot.json` + live heartbeats; per-lane sub-rows for
  every `control/status*.md`; freshness guarded by
  `scripts/check_roster_freshness.py` (4h bar; blocking on regen +
  `claude/*` PRs).
- **Owner queue**: `docs/owner-queue.md` (curated, stable `OQ-` slugs) fed by
  the generated `docs/owner-queue-candidates.md`; merged/closed-citation
  drift probed by `scripts/check_owner_queue.py` (advisory in the regen
  workflow, blocking when run direct).
- **Evidence index**: `docs/evidence-index.md` (generated with the roster) —
  each lane → its current-state / latest session card / retro, pinned at the
  verified HEAD.
- **Control bus**: `control/` inbox ORDER grammar + status heartbeat +
  one-file-per-claim `control/claims/`, CI-enforced by `substrate-gate.yml`.

### Seat-era state (2026-07-18) — seat live, loop running

**The fleet-management seat is live and the autonomous loop runs.** Agents
**land their own and sibling green PRs directly** — MCP/REST `merge_pull_request`,
the draft→ready flip, or arming auto-merge, all normal agent work, not owner-gated
(fm #308/#309, 2026-07-18); the repo's `merge-on-green.yml` enabler is a
belt-and-suspenders backstop lander, not the only path. A one-off platform refusal
is treated as **transient** — attempt once, record the exact error, take the next
slice; if it persists, hand it to the hub chat, never to the owner-queue.

- **Wake chain armed agent-side.** The failsafe + pacemaker chain is armed:
  failsafe `trig_01Bo7dZxM9xz2hwR36L424Z8`
  (`Fleet Manager failsafe wake`, cron `30 */2 * * *`, enabled, coordinator-bound
  dead-man, persist_session) + a pacemaker `send_later` chain (native MCP
  scheduling via worker ToolSearch). **I4 MANAGER-FAILSAFE → SATISFIED.** The
  earlier "self-scheduling wall" was misdiagnosed — a Bash-fallback path + a
  nondeterministic classifier, not a hard wall (see [CAPABILITIES.md](CAPABILITIES.md)
  2026-07-17 UPDATE); `OQ-FM-WAKE-CHAIN-ARM` is RESOLVED agent-side.
- **1 open PR in this repo** — this doctrine-docs sync, PR #313
  (`claude/fm-doctrine-docs-sync-0718`, born-red until its card flips). Agents merge
  their own green PRs directly (MCP/REST `merge_pull_request`) or via the
  `merge-on-green.yml` enabler; the draft→ready flip and the merge are both normal
  agent work, not owner-gated (fm #308/#309). The 2026-07-17 fleet-wide backlog clear
  (owner close-out ~09:17–10:19Z — websites #380 merged/#359 closed · pokemon-mod-lab
  #87 closed · gba-homebrew #153 + superbot-idle #145 merged · superbot-games #149
  closed) still stands; detail: [owner-actions-2026-07-17.md](archive/owner-actions-2026-07-17.md).
- **First build set landed tonight (2026-07-18): the S3/S5/S9 advisory-checker
  trio is COMPLETE** (NEXT-TASKS.md §"First build set"). All three are stdlib-only
  `scripts/`-side checkers with a provenance + kill-switch header, `--selftest`, and
  ADVISORY severity (never merge-blocking, not wired into `bootstrap.py check`):
  `check_fleet_triage_staleness.py` (S3) · `check_docs_links.py` (S5) ·
  `check_capabilities_wall_age.py` (S9); joined 2026-07-19 in the same advisory
  tier by `check_lane_liveness.py` (fm #350, R27 idle detection),
  `check_capabilities_grammar.py` (fm #358) — format linter for the
  CAPABILITIES.md append surfaces, giving the S9 ager firm parsing ground —
  and `check_label_hygiene.py` (fm #370) — nothing-stuck hold-label detector
  (fleet-wide `do-not-automerge`/`owner-held`/variant definitions + open
  applications; `--strict` exits 1 only on an application to an OPEN item;
  the verification command for `OQ-LABEL-DEFS-DELETE`),
  and `r30_merge_check.py` (fm #372) — the R30 workflow-PR 3-point pre-merge
  verification mechanized (`--repo owner/name --pr N`): Codex review at the
  EXACT head SHA (inline + summary P1/P2 scan) · every check run + legacy
  status green · whole-file secret+egress scan of the head workflows with
  STOP on patch-less/oversized diffs; evidence per point + PASS/REVIEW/STOP
  (exit 0/2/1), fail-safe — absent/stale Codex is REVIEW, never PASS; the
  agent still decides and the script merges nothing
  ([workflow-pr-merge-policy.md](workflow-pr-merge-policy.md)).
- **Apparatus scaffolding — under sizing review.** The `control/` message-bus and
  roster/telemetry autogen are historical scaffolding; whether the smaller fleet
  revives them is the open **sizing decision** at [NEXT-TASKS.md](NEXT-TASKS.md)
  item 3 (recommendation: keep `merge-on-green.yml` + the advisory checkers;
  re-scope the heavier self-poll roster/relay autogen). The workflows are
  **not deleted**.
- **Owner-facing sources:** [owner-queue.md](owner-queue.md) (durable active owner
  asks) → [NEXT-TASKS.md](NEXT-TASKS.md) (the manager's task set) →
  [owner-actions-2026-07-17.md](archive/owner-actions-2026-07-17.md) (the paste-ready
  fleet-wide action list).

## 2026-07-11 archive-day session docs

The 2026-07-11 coordinator-seat archive set (read-path links; the
control/status.md heartbeat that previously referenced these was overwritten
by the successor's 23:50Z heartbeat, PR #97):

- [`findings/manifest-parallel-run-2026-07-11.md`](findings/manifest-parallel-run-2026-07-11.md)
- [`planning/order-016-followups-2026-07-11.md`](planning/order-016-followups-2026-07-11.md)
- [`retro/archive-ready-2026-07-11.md`](retro/archive-ready-2026-07-11.md)
- [`retro/coordinator-seat-2026-07-11.md`](retro/coordinator-seat-2026-07-11.md)
- [`succession/coordinator-handoff-2026-07-11-evening.md`](succession/coordinator-handoff-2026-07-11-evening.md)

## Superseded sections lifted from `current-state.md`

Both were already badged *preserved, superseded* in place; they are kept
here so the live file carries only what is current.

### Historical next-action text — preserved, superseded

> Everything from here to **Review rhythm** is the old seat-era routing text.
> It remains as provenance and must not override the current paragraph above.

**Next action:** the flagged **apparatus SIZING decision** —
[NEXT-TASKS.md](NEXT-TASKS.md) item 3. The fleet is smaller now, so the
self-poll roster/ORDER-relay autogen may be over-built; recommendation (a flagged
decision, **not** yet executed): keep `merge-on-green.yml` + the S3/S5/S9 advisory
checkers, re-scope the heavier roster/telemetry autogen unless a real multi-seat
fleet returns. Then the standing secondary task — groom `docs/ideas/` down its
lifecycle.

**What supersedes this ledger's next-action:**
[findings/2026-08-05-foundation-continuation.md](findings/2026-08-05-foundation-continuation.md)
— the revised order of work (foundation before rebuild) and the **certainty
legend** that governs how to read every dated claim in this repo. Its follow-on,
[findings/2026-08-06-checker-classification.md](findings/2026-08-06-checker-classification.md),
carries the kit's checker classification, the measured gate-noise figures, and
the boot-path audit of both repos. Until 2026-08-06 neither was referenced from
any read-path doc — they were reachable only by being handed a prompt that named
them.

**The provenance mechanism — measured, and it reverses the design:**
[findings/2026-08-06-provenance-mechanism-measured.md](findings/2026-08-06-provenance-mechanism-measured.md)
— three controlled Vertex calls establish that **an unframed reviewer endorses
whatever it is shown**, including a design this estate had already superseded,
whose specific defect it praised as the best part. The same model, same input,
with the owner-stand-in system prompt returned three real objections and one
defect three deep-research reports had missed. Also lands the **11-item failure
corpus** — which every score quoted in either repo had been measured against
while it existed only in a chat transcript — and the correction PL-015 needs in
substrate-kit's register. Read it before touching `substrate-kit#580`.

**Read this if you read nothing else:**
[owner-reflection-2026-07-21.md](owner-reflection-2026-07-21.md) — the owner's
own thesis on autonomous-agent work (the wall is *verification*, not capability),
how he works, the "real mind" direction he wants agents to grow toward, and a
standing instruction to **decide rather than default to asking**. Read it before
picking up any owner-facing work.

**Read next:** [owner-queue.md](owner-queue.md) (what waits on the owner) →
[NEXT-TASKS.md](NEXT-TASKS.md) (the manager's task set) →
[fleet-triage.md](fleet-triage.md) (keep/replace/archive register) →
[idea-routing-2026-07-18.md](archive/idea-routing-2026-07-18.md) (Ideas-Lab routing) →
[playbook.md](playbook.md) (operating rules R1…). The `docs/roster.md` /
`control/` bus files are under the sizing review above — read them as historical
until that decision lands.

### Historical review rhythm — preserved, superseded

Manager verifies against repos (git evidence), never against agent reports
(playbook R2); owner reviews via docs/owner-queue.md and orders via
control/inbox.md. **Landing is agent-owned:** agents open PRs ready and **merge
their own and sibling green PRs directly** — MCP/REST `merge_pull_request`, the
draft→ready flip, or arming auto-merge — with the `merge-on-green.yml` enabler as a
backstop lander. Merging is normal agent work, not owner-gated; never route a
mergeable green PR to the owner (fm #308/#309, 2026-07-18). A one-off platform
refusal is treated as **transient** — attempt once, record the exact error, take
the next slice; if it persists, hand it to the hub chat, not the owner-queue.
