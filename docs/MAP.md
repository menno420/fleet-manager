# The map — every part of this repo, one line each

> **Status:** `living-ledger`
>
> The router the front door promises: `README.md` → this map → any area → any
> file, three links or fewer. One line per area — what it is, its **tier**, and
> where its own README is. Depth lives behind the links, never here.
> Design and the owner's directive: [the navigation plan](planning/2026-08-10-repo-navigation-plan.md).

## Where to write

| What you have | Home | Boundary |
|---|---|---|
| A product runbook, release or roadmap | Owning repository via [ESTATE](ESTATE.md) | Keep only the route and cross-project implications here. |
| A cross-project ruling or question | [Decisions](decisions.md) or [owner queue](owner-queue.md) | Cite the decision once in its ledger. Use [Q references](q-index.md) for product decisions. |
| An idea, approved plan or measurement | [Ideas](ideas/README.md) → [planning](planning/README.md) · [findings](findings/README.md) | Put measured evidence in a dated finding. Link it from the plan. Use the existing index generator. |
| A recurring agent error | [Traps](traps.md) | Start with evidence. Promote a proven prevention after review. |
| A handoff | [Fleet session](../.sessions/README.md) or [activity](activity/README.md) | For another repo update its own card and the affected [entry](repos/README.md). Private evidence stays local. |
| A finished record | Its existing subject area or [archive](archive/README.md) | Confirm incoming links, generator and runtime dependencies before moving. |

Use [the workflow](conventions/README.md) for the claim, review and release steps. Generated files belong to their source or generator.

## The three tiers

| tier | meaning | your obligation |
|---|---|---|
| **CORE** | orientation | follow the applicable route in [`README.md`](../README.md) |
| **TASK** | live surfaces | read when your task touches them; routed from here and the boot table |
| **RECORD** | the estate's memory | never required for orientation; preserved and dated — provenance, **not certified accuracy** (this audit found record-tier claims false when written) |

A `RECORD` area is not unimportant — it is why the estate can prove what
happened. It is simply never the answer to "what should I do now?", and a claim
inside one is evidence *about* its date, to verify like any other claim.

## Root files

| file | tier | what it is |
|---|---|---|
| [`README.md`](../README.md) | **CORE** | The front door: the story, task routes, this map. |
| [`AGENTS.md`](../AGENTS.md) | RECORD | Deferred successor draft. Start at README for live guidance. |
| [`CONSTITUTION.md`](../CONSTITUTION.md) | TASK | The working agreement: act-vs-ask rails, owner-only classes, how rules change. |
| [`MISSION.md`](../MISSION.md) | RECORD | The seat-era mission (era-bannered 2026-08-08); the program's NOW pointer replaced it. |
| [`bootstrap.py`](../bootstrap.py) | TASK | The vendored substrate-kit engine (GENERATED — never edit). `python3 bootstrap.py check --strict` is the one local gate. |
| `substrate.config.json` · `project.index.json` | TASK | Kit host configuration (version, docs root, badge vocabulary, cadences) and the kit's context-pack index. |
| `.session-journal.md` | RECORD | The kit's cross-session process-memory template — still unfilled placeholders. |

## Top-level areas

| area | tier | what it is |
|---|---|---|
| [`.codex/`](../.codex/hooks/README.md) | TASK | Prompt and Stop adapters. Verify local loading. |
| [`.claude/`](../.claude/CLAUDE.md) | TASK | What a Claude Code session loads at boot: the boot file, the hooks ([hook README](../.claude/hooks/README.md), one section each), the skills ([`SKILLS-local.md`](SKILLS-local.md), one line each). Counts deliberately not stated — derive them from `.claude/hooks/*.py` and `.claude/skills/*/`. |
| [`docs/`](#docs-areas) | mixed | The records home — every subdirectory mapped below. |
| [`.sessions/`](../.sessions/README.md) | TASK | The live session-card protocol — your born-red card is the in-flight claim parallel sessions see, and it flips complete last. Completed cards are records. |
| [`.substrate/`](../.substrate/hooks/README.md) | TASK | Kit state, staged skill copies, the guard-fire telemetry ledger, banked rollback dists. Kit-owned. |
| [`scripts/`](../scripts/README.md) | TASK | Repo-side checkers and generators; `scripts/preflight.py` is what CI's gate actually runs. |
| [`tools/`](../tools/README.md) | TASK | Estate tooling: the false-wall and doc-route checkers (required-check inputs), gemini delegation, guard tests. |
| [`.github/workflows/`](../.github/workflows) | TASK | Four workflows; `substrate-gate.yml` is THE required check; the roster pair is retired (banners inside). |
| [`control/`](../control/README.md) | RECORD · mixed | Retired orders, status and inbox. [Legacy claims](../control/claims/README.md) still have kit checks. Fleet uses a session card plus open PR for new work. |
| [`telemetry/`](../telemetry/README.md) | RECORD | Committed trigger snapshots for the retired roster machinery. |
| [`projects/`](../projects/README.md) | RECORD | Console packages (instructions/prompts) for the terminated autonomous seats. |
| [`registry/`](../registry/README.md) | RECORD | Generated lane registry, frozen at generation #430 (2026-08-06). |
| [`environments/`](../environments/README.md) | TASK ·mixed | The environment registry (no-secret-values hard rule) — `setup-base.sh` + specs live, routed from [`execution-surfaces.md`](execution-surfaces.md); per-seat scripts are records. |
| [`templates/`](../templates/README.md) | RECORD | The seat-era worker preamble template. |

## docs/ areas

| area | tier | what it is |
|---|---|---|
| [Intent](intent.md) · [state](current-state.md) · [program](planning/2026-07-26-consolidation-program.md#current-step) | CORE for estate work | Follow the [applicable route](../README.md). |
| [Fleet history](fleet-account-2026-07-26.md) · [owner reflection](owner-reflection-2026-07-21.md) | RECORD | Context for the full review. |
| [Execution surfaces](execution-surfaces.md) | TASK | Dated measurements. Probe again on this machine. |
| [`current-state-shipped-log.md`](current-state-shipped-log.md) | RECORD | The hub's merged-work log plus the seat-era sections lifted off the boot path (OD-17, 2026-08-22). Provenance, never orientation — `current-state.md` keeps the recent window. |
| [`../owner/`](../owner/README.md) | **CORE** | **The owner's single attention surface** — one generated index (`tools/gen_owner_index.py`) sweeping the sources below into four sections: decisions owed, open questions, documents written for his hand, ideas awaiting triage. Root-level, not under `docs/`, because it is his front door rather than a document class. Never hand-edit the index; add siblings beside it. |
| [`owner-queue.md`](owner-queue.md) | TASK | The consolidated queue of genuinely owner-only asks (`OQ-` slugs). |
| [`owner-steps-2026-08-21-laptop-setup.md`](owner-steps-2026-08-21-laptop-setup.md) | TASK | The owner's local-machine setup: installing Claude Desktop + Claude Code on his Windows laptop (x64), and what a local session reaches that a cloud container cannot. |
| [`activity/`](activity/README.md) | TASK | **What every session did, wherever it ran** — the derived index of session cards across every repository, plus the hand-written lane for work that touches no repository (laptop, ChatGPT, Drive). The answer to "what happened while I was away", and the only place a *local* session's work is visible from a cloud one. |
| [`owner-comments/`](owner-comments/README.md) | TASK | Durable **public** repository-specific owner feedback: exact JSON records, a stable routed index per ESTATE row, a cheap derived root index, and consumed history preserved by move rather than deletion. |
| [`decisions.md`](decisions.md) | TASK | The `[D-NNNN]` decision ledger (append-only). |
| [`CAPABILITIES.md`](CAPABILITIES.md) | TASK | The verified capability/wall ledger + THE DISCOVERY RULE. Append-only below the seed fence. |
| [`traps.md`](traps.md) | **CORE** | The trap register (D3 / roadmap § 5.4) — the estate's recurring **execution** mistakes in TRAP · TRIGGER · WHY · REQUIRED PREVENTION · VERIFY · ORIGIN form. You are not meant to read it at the moment you need it: six of its seven entries are delivered by `doc-routes` at the point of action. CAPABILITIES records what the estate *can do*; this records what it keeps *getting wrong*. |
| [`SKILLS-local.md`](SKILLS-local.md) · [`SKILLS.md`](SKILLS.md) | TASK | The installed skill roster (one line each — the file carries its own count) and the ⚠ re-apply table for kit upgrades. |
| [`ESTATE.md`](ESTATE.md) | TASK | The estate index — every repository the account holds, one line each: what it is, state, aliases, canonical entry, Layer-2 link. The "which repo owns this?" router. |
| [`repos/`](repos/README.md) | TASK | Layer 2 — per-repo entry points and handoffs (coverage table inside; unbuilt repos are on demand, each with an ESTATE.md row). |
| [`providers/`](providers/README.md) | TASK | Per-provider capability references (Claude, ChatGPT, Gemini, Grok, …). |
| [`conventions/`](conventions/README.md) | TASK | Shared workflow, claims, review, handoffs and legacy conventions. |
| [`planning/`](planning/README.md) | TASK | Plans, the program, the roadmap, this map's design. Index inside distinguishes live from superseded. |
| [`audits/`](audits/README.md) | RECORD ·mixed | Dated audits — except the [full-read audit](audits/2026-08-10-full-read/README.md)'s `findings.md`, which is **TASK**: the live edit-pass worklist. |
| [`findings/`](findings/README.md) | RECORD ·mixed | Dated findings — except the two ★ read-path entries (foundation-continuation, checker-classification), which are **TASK**: read before acting on the program's next-actions. |
| [`ideas/`](ideas/README.md) | TASK | The idea backlog and its lifecycle. |
| [`prompts/`](prompts/README.md) | RECORD · mixed | Retired seat prompts. Check [the prompt ledger](prompts/README.md) for current exceptions. |
| [`experiments/`](experiments/README.md) · [`research/`](research/README.md) · [`proposals/`](proposals/README.md) · [`retro/`](retro/README.md) · [`succession/`](succession/README.md) | RECORD | Pre-registered experiments · 2026-07-12 research corpus · seat-era proposals · retros · handoffs. |
| [`archive/`](archive/README.md) | RECORD | Finished dated pages, moved out of `docs/` on 2026-12-22 so the folder shows what is live. One line each inside. |
| [`fleet-inconsistencies-2026-07-13.md`](fleet-inconsistencies-2026-07-13.md) · `eap-*` | RECORD | Records of the EAP era that stay in `docs/`: the first because the final EAP mail links to it, the rest because they are undated accounts other records build on. |

## If you are lost

You are in a **records home**: most of what you can see is memory, and the small
live core is the task routes in [`README.md`](../README.md). When a document
here contradicts a live surface, the live surface wins; when two records
disagree, the later date wins; when it matters, the committed tree beats both.
