# Loose ends — 22 December 2026

> **Status:** `owner-guidance`
>
> `DERIVED` = a session's advice · your answers go in the last column, or just say them in a session.
> Nothing on this page was closed or deleted.

## Three open pull requests in fleet-manager

| pull request | my advice | why | your answer |
|---|---|---|---|
| [#1042](https://github.com/menno420/fleet-manager/pull/1042) last questions for the EAP mail | **close** | You sent the mail on 19 September. The questions were meant for before that. | |
| [#1050](https://github.com/menno420/fleet-manager/pull/1050) price-comparison site | **close, keep the branch** | It is finished and [online](https://menno420.github.io/fleet-manager/), and closing does not take it offline. It does not belong in this repo. If you want to go on with it, give it its own repo. | |
| [#1051](https://github.com/menno420/fleet-manager/pull/1051) Slingy Spider APK notes | **close** | It holds one started session card and nothing else. The real work landed in `spider-swing` (#184). | |

## Old branches

| repo | safe to delete | keep for now |
|---|---|---|
| fleet-manager | **144** of 147 (138 merged, 6 with nothing you need) | the 3 above |
| superbot | **30** of 50 (12 merged, 18 with nothing you need) | 13 parked update PRs, 5 with your own screenshots, 2 with notes worth a look |

- **My advice:** let a session delete the 174 safe ones. Say *"delete the safe branches"*.
- **Your screenshots:** 91 files in 5 superbot branches. The ones you needed were added to the repo
  separately; 53 of the originals are only there. Keep them if you have no other copy.
- Every branch, with the reason: [`2026-12-22-old-branches.md`](../docs/findings/2026-12-22-old-branches.md).

Your answer:

## Two things I assumed

- **SuperBot is no longer frozen.** In August you called it frozen. Since 16 December you have asked
  for work on it, so the pages now say it is live and being improved. *Right?*
- **The EAP mail is done.** I found it in your sent mail (19 September) with a reply on the 21st, and
  closed it on your waiting list.

Your answer:

## Still yours to pick for SuperBot

In [`docs/owner-queue.md`](../docs/owner-queue.md), under `OQ-SUPERBOT-LIVE-PICKS`. The one that decides
what gets built next is (A): AFK, birthdays or autoresponders.
