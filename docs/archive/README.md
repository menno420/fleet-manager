# archive — finished records, kept to look back at

> **Status:** `reference`

**What belongs here:** a dated page whose moment has passed. Nothing in it is a task, a rule or the
current state. It is kept because other records cite it.

**What does not:** anything a session still acts on, a record that has a folder for its subject
([`findings/`](../findings/README.md), [`audits/`](../audits/README.md),
[`retro/`](../retro/README.md)), or a page that something outside this repository links to.

**How a page gets here:** Check outside citations, scripts, generated inputs and anchors first. Keep externally linked records in place. For an authorized move, preview `python3 tools/archive_move.py docs/<page>.md --to docs/archive`. Inspect the proposed link changes, repeat with `--apply` only after review, then verify the diff and inbound links. Mark the moved page historical and add its entry below. Keep the final EAP draft at its checked path. Moving it can skip the mail checks in [repo_checks.sh](../../scripts/repo_checks.sh).

Moved 2026-12-22, all from the autonomous-Projects program that closed on 2026-07-21:

| Page | What it was |
|---|---|
| [`handoff-2026-07-09.md`](handoff-2026-07-09.md) · [`handoff-2026-07-10.md`](handoff-2026-07-10.md) | one manager session handing over to the next |
| [`merge-queue-2026-07-09.md`](merge-queue-2026-07-09.md) | the pull requests open that evening, and what to do with each |
| [`launch-readiness-2026-07-10.md`](launch-readiness-2026-07-10.md) | the checklist before each Project restarted |
| [`eap-final-night-worklists-2026-07-13.md`](eap-final-night-worklists-2026-07-13.md) | the last night's task list per repository |
| [`eap-final-recon-2026-07-14.md`](eap-final-recon-2026-07-14.md) | the state of each repository on the last day |
| [`eap-owner-checklist-2026-07-14.md`](eap-owner-checklist-2026-07-14.md) | what the owner still had to click that day |
| [`eap-final-email-draft-2026-07-14.md`](eap-final-email-draft-2026-07-14.md) | the July feedback mail. The current one is [E1's draft](../planning/2026-08-24-final-eap-email-draft.md) |
| [`pre-reboot-review-2026-07-15.md`](pre-reboot-review-2026-07-15.md) | 48 hours of activity, and a plan to consolidate |
| [`pr-landing-audit-2026-07-16.md`](pr-landing-audit-2026-07-16.md) | why pull requests merged when they did |
| [`owner-actions-2026-07-17.md`](owner-actions-2026-07-17.md) · [`owner-steps-2026-07-18.md`](owner-steps-2026-07-18.md) | the owner's action lists. The live one is [`owner-queue.md`](../owner-queue.md) |
| [`idea-routing-2026-07-18.md`](idea-routing-2026-07-18.md) | which tested ideas were meant for which repository |

`docs/fleet-inconsistencies-2026-07-13.md` is just as finished and stays where it is: the final EAP
mail links to it by its web address.
