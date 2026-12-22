# What is hard to find in the other active repositories

> **Status:** `reference` — measured 2026-12-22 on each repository's `main`. Nothing was changed there.

fleet-manager and superbot got their front doors on 2026-12-22 (fm #1077, #1079, sb #2505, #2506).
This is the same question asked of the seven other active public repositories: starting at `README.md`,
can you reach what is going on now?

**The answer is the same nearly everywhere: the README says what the thing is, and stops there.** No
README links to `docs/current-state.md`, so the page that says where the work stands cannot be reached
by clicking.

| repo | pages in `docs/` within three clicks of the README | what is hard to find |
|---|---|---|
| `spider-swing` | 25 of 80 | The README calls the name undecided and never says **Slingy Spider**, the name it is published under. It names the state page as plain text in line 345. The state page is 669 lines long. `docs/planning/` holds only three finished briefs of 1 August. |
| `websites` | 1 of 67 | The README describes the sites as still to be built and gives **no web address**; they have been live for months. Plans sit in both `docs/plans/` and `docs/planning/`. `docs/NEXT-TASKS.md` says its own queue is empty and points at a July plan. |
| `product-forge` | 1 of 29 | The README never mentions **phone-controller**, the app that is the reason the repo is kept. It describes a build seat that no longer exists. `docs/current-state.md` is the unfilled template. |
| `couch-legend` | 10 of 33 | A good page for players. No way from it to the state of the work or the open questions. |
| `creator-kit` | 0 of 18 | A good page for using it. Seven pages in `docs/`, the state page among them, are templates with `${...}` still in them. |
| `substrate-kit` | 0 of 140 | The README has no links at all. `docs/NEXT-TASKS.md` rightly points at the list kept here, but nothing points at `docs/NEXT-TASKS.md`. |
| `spider-bot` | 4 of 7 | The best of the seven. What it lacks is a page that says where the work stands; that is kept here, in [`repos/spider-bot/`](../repos/spider-bot/README.md). |

Not looked at: `estate-backups` and `mornight-library`, both private.

## What would fix it

**One "Start here" block at the top of each README**, as in superbot: what it is, whether it is live and
where, the state page, the plan, the questions waiting for the owner. About ten lines and one small PR
per repository, no files moved. Three need a little more:

1. `websites`: rewrite the README's "What's landing here" as what is there, with the addresses, and
   put `docs/plans/` into `docs/planning/`.
2. `product-forge`: name phone-controller first. If it gets its own repository (program step R2), do it
   there instead.
3. `creator-kit`: fill in the state page or remove the empty templates.

One mention went stale by a move here: the `product-forge` README names superbot's
`docs/planning/round3-founding-package-product-forge-2026-07-10.md`, which is now in
`docs/archive/planning/`. It is text, not a link. No link in the seven repositories points at a page
that moved (`MEASURED`, 107 moved pages).

Moving files comes after that, with [`tools/archive_move.py`](../../tools/archive_move.py). `websites`
and `substrate-kit` have the most to gain.

**How it was measured:** each repository cloned at `main`; relative links followed from `README.md`,
where a link to a folder counts as a link to that folder's `README.md`. `docs/` is every tracked
Markdown file below it, plus `products/` in `product-forge`.
