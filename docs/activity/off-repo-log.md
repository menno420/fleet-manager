# The off-repo log — hand-written lane

> **Status:** `living-ledger`
>
> **What this file is:** the record of work that touches **no repository** and
> therefore cannot be derived from anything. Laptop setup. A ChatGPT or Gemini
> sitting. A Drive reorganisation. An install, a subscription, a device paired.
> A decision taken in a chat and acted on outside git. It is the other half of
> [`estate-log.md`](estate-log.md), which is generated and covers repository
> work automatically.
>
> **What it is NOT:** a diary, a task list, or a place for repository work. If
> the work produced a commit, it belongs in that repository's `.sessions/` card
> and the generated lane will pick it up — writing it here as well creates two
> records that will disagree.
>
> **Who writes here:** any session, local or cloud, and the owner. One command:
>
> ```bash
> python3 tools/estate_activity.py log \
>   --venue local-desktop \
>   --title "what happened, in six words" \
>   --agent "opus-5" \
>   --touched "FreeCAD library, godot/workbench.tscn" \
>   --why "..." --state "..." --next "..."
> ```
>
> Then commit. Any field you leave out reads `unstated`, which is a legitimate
> answer and better than an invented one.
>
> **Venue vocabulary** (the closed set, shared with the session-card
> `📍 Venue:` line): `local-desktop` · `local-cli` · `cloud-container` ·
> `codex-cloud` · `chatgpt-work` · `other`.

## Entries, newest first

*Entries begin 2026-08-26.* The lane opened 2026-08-26 and is deliberately **not**
backfilled: a reconstructed diary reads exactly like a remembered one.

A seed entry about `creator-kit` was written here and removed the same day
(`@codex`, fm #947) — it recorded a **commit**, which this file's own contract
sends to the repository lane, and `creator-kit` already appears in
[`estate-log.md`](estate-log.md)'s invisible-work section. The reconstruction
survives where it belongs, in
[the visibility finding](../findings/2026-08-26-cross-session-visibility.md) § 3.
The first operational entry violating the boundary the file had just drawn would
have taught the next session the wrong rule.

<!-- newest entry goes directly below this line -->

### 2026-12-18 — mornight-library: Day 5 + Day 6 readied in /admin; week plan; local-session prompt

- **venue:** `cloud-container`
- **agent:** claude-code
- **touched:** mornight-library live /admin (day-06 retitled 'One Step at a Time', short draft; owner un-drafted Day 5 + Day 6)
- **why:** Owner: keep days small, save the big letters for later in the week; singing recording not ready for Day 6
- **state left:** Days 1-6 live and opened. Day 7 (Sat 19 Dec 00:00 UTC) draft with artwork placeholder. secret-window + secret-spell still drafts (CRESCENT blocked). Singing letter parked in docs/ideas/letter-drafts-2026-12-12.md
- **next:** Owner local session: Day 7 before 00:00 UTC 19 Dec, then the secrets chain and the week plan

### 2026-08-28 — Laptop: instant file search wired and Start-menu web search disabled

- **venue:** `local-desktop`
- **agent:** claude
- **touched:** OneDrive Hub docs; Everything.ini; HKCU search settings
- **why:** owner asked why file search was not instant; Everything had no route into daily use
- **state left:** done: Everything toggle hotkey Ctrl+Shift+Space (probe-verified); cloud/history/highlights search toggles off (owner had already set the web-suggestions policy himself); hub capabilities+current-state corrected
- **next:** hygiene detector/skill/hook prototype on the hub (OD-24), venue: OneDrive hub session
