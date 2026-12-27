# `tools/` — Estate tooling

> **Status:** `reference`
>
> **Tier: TASK** — live; read when your task touches it.
> Where you are in the estate: [the map](../docs/MAP.md).

### Choose the source before editing

| Output or task | Start here |
|---|---|
| Owner attention | [Owner index generator](gen_owner_index.py). Edit the underlying queue or owner records. |
| Findings and workbook progress | [Findings generator](gen_findings_index.py) and [workbook generator](gen_workbook_progress.py). Verify generated output after a source change. |
| Session activity | [Activity instructions](../docs/activity/README.md) and [activity tool](estate_activity.py). Keep private machine records local. |
| Archive a finished record | [Archive procedure](../docs/archive/README.md) and [move tool](archive_move.py). Review incoming links and checkers first. |
| Required checks | [Repo checks](../scripts/repo_checks.sh) and [preflight](../scripts/preflight.py). Tool presence alone does not establish enforcement. |

### Tool inventory

The two checkers at the top run inside the REQUIRED `substrate-gate` check with
`--strict`. The four hook-adjacent `test_*` files are executable suites for the hook
implementations under `.claude/hooks/` and `.codex/hooks/`.

| file | what it is |
|---|---|
| `check_doc_routes.py` | Validator for .claude/hooks/doc-routes.json — duplicate ids, empty `says`, prompt-route bar 4, uncompilable regex, missing docs, and patt…. |
| `check_no_false_walls.py` | Heuristic scanner banning present-tense standing capability-denial claims across 5 living/binding docs, with a large negation-scope/exemp…. |
| `gemini_delegate.py` | CLI (bundle/run/verify) that ships a globbed corpus to Gemini under a file+line+quote citation contract and mechanically verifies every r…. |
| `install_root_hooks.py` | Rescue script that merges this repo's hook registrations into whichever directory is the live session root, for the multi-root case where…. |
| `test_change_guard.py` | Regression suite for the change_guard hook covering malformed table delimiters, fence identity, dash-prefixed grep fragments, .substrate …. |
| `test_trigger_tools_guard.py` | Both-directions suite for the trigger_tools_guard hook: deny/warn/silent expectations across MCP tool spellings, Bash route-arounds, here…. |
| `test_codex_hooks.py` | Contract suite for the repo-local Codex prompt-router and Stop adapters, including the exact active-platform registration command from a nested directory. |
| `render_eap_mail.py` | Renderer + word counter over the final EAP mail's COPY block — plain text for a Gmail compose (emphasis stripped, paragraphs unwrapped), `--html` for rich paste, `--eml` for a real openable message, `--count` for the figure the one-page decision turns on. Ships `--selftest`, demonstrated to fire. |
| `check_eap_figures.py` | Reads the word/emphasis figures the E1 documents *state* and compares them against what the mail actually contains, across the draft and the session card. Reports a moved phrasing as loudly as a wrong number, and re-runs itself against a corrupted copy so its exit code means something. |
| `estate_activity.py` | The cross-session activity log's engine, two subcommands. `refresh` reads the `.sessions/` directory of every non-archived **public** repository (private ones are left out before anything is read, because the log is public; it says only how many) and rolls the cards in a rolling window into `docs/activity/estate-log.md`, including an **invisible-work** section naming repositories that were pushed and left no card. `log` appends one entry to the hand-written lane for work that touches no repository at all. Runs off `$GITHUB_PAT` over direct egress **or** the `gh` CLI, so the same command is correct in a container and on the owner's laptop. A session that cannot list the account passes the `list_repos` answer with `--account FILE`; a repository it could not read is named as not checked. Advisory — the log is wired into no gate; its tests (`test_estate_activity.py`) are. |
| `archive_move.py` | **The way to move a file in any repository** (`--repo PATH`). Finds every mention of it in links, prose, code and data, rewrites them, then moves the file; use it instead of `git mv docs/old.md docs/archive/`. It refuses if a working link would break. Dry run unless `--apply`. `--also PATH` fixes another checkout's mentions too; `--refuse-if-mentioned-in disbot` protects the live bot's source. It lists what it leaves and what a person should read. Tests: `test_archive_move.py`, in the local gate. |
| `owner_comments.py` | Fleet Manager's public owner-feedback contract: validates JSON records against ESTATE identities, regenerates the cheap root index and every stable per-repo README, and consumes by moving a record into preserved history while updating both indexes. `check` is required-gate input. |
| `test_owner_comments.py` | Regression suite for record/schema/path/lifecycle validation, exact-wording preservation, active-vs-consumed indexes, failure and hard-exit recovery, committed-blob bytes, cross-process locking, and direct/alias/Layer-2 routes. Required-gate input. |
| `test_doc_route_patterns.py` | Regression suite for the two TRAP-004 routes, read from the live `doc-routes.json` so it fails on a real edit rather than going stale: 10 must-fire sentences (each one an agent in this estate actually wrote), 3 that must stay silent, and 4 shallow-clone command forms. Exists because the 2026-08-26 widening of `claim-beyond-the-sample` silently deleted the `every <singular> in` coverage it already had — nothing tested the table, so narrowing it looked identical to widening it. |
| `estate_baseline/` | The `estate` seed baseline's tools, added 2026-09-04 (fm #1020; `row_delta.py` fm #1036). `delta.py` answers the fresh-start plan's own question — *has this repository's information changed since the evidence that measured it?* — by resolving the default-branch commit at or before an anchor date (the 2026-08 audit wave recorded almost no SHAs, so the measurement point is recovered from the date) and comparing it to the live tip; it decides **movement only**, because `WEAK_OR_INCOMPLETE` and `NEW` are judgements about the prior evidence and live in `anchors.tsv`. `seed_rule.py` is the survival rule for a proposed seed claim, plus the field audit that parses the rule's own source (0 unread fields) and 12 kill/survival fixtures. `build_manifest.py` turns the audit fleet's retained journal into the deterministic seed manifest, applying a refuter's dissent **in aggregation** and publishing what the rule kills rather than dropping it. `row_delta.py` is the ROW-level instrument: for every manifest row it resolves the cited path at the SHA the row was verified at and at the live tip and compares the git objects, so a `carry` whose file moved reads `SOURCE_MOVED` while an unmoved file inside a moved repository reads `SOURCE_UNCHANGED`; provenance it cannot resolve to a path and a commit is published `UNCHECKABLE:<reason>`, which is the path/instant validator the baseline's § 12 item 10 lacked. `test_delta.py` (7 unit branches + 11 live controls over the real estate), `test_row_delta.py` (provenance shapes, SHA forms, the classifier, and live positive/negative controls including three unmoved files inside moved repositories) and `test_manifest.py` (the aggregation fixture, now also the subject-form overclaim and the `canonical_state_source` column) are their fixtures. Advisory — wired into no gate; re-run at seed time. |
| *…8 more* | see the files themselves — each gist is in [the audit's raw record](../docs/audits/2026-08-10-full-read/raw/gists.tsv). |
