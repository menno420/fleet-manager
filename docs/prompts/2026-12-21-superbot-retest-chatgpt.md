# SuperBot re-test — ChatGPT prompt (2026-12-21)

> **Status:** `reference` · paste-ready, preflight run 2026-12-21 at superbot `d9cede7` (sb #2488
> live). Linked from `docs/repos/superbot/README.md` (sb #2488 thread).
>
> Paste everything below the line into ChatGPT (Work / agent with Discord open). Written after
> sb #2482–#2488 landed; it re-tests those fixes and the owner's two focus areas.

---

You tested **SuperBot** (Discord bot, client ID `1403818430758654132`) on 20 December 2026 in the
server "SuperBot Test 2026-12-20" and wrote a report with ten problems. Since then, seven updates
went live to fix that report and to act on the owner's feedback. Please test again, as a new
server owner would, and write a new report.

## Use a NEW server

Create a fresh server: Discord template **Local Community** → **For a club or community**, named
**"SuperBot Test 2026-12-21"**. Install SuperBot with the same install link as last time and accept
its default permission. A new server matters because several fixes change what the first setup
creates (private log channels, a Staff-role button, the setup checklist). The old server already
has channels and settings from the old build, so it can't show that.

Afterwards, spend five minutes in the **old** server too: open `!settings` → Logging and check
whether it now warns you that #server-log / #mod-log can be read by everyone. That server's log
channels were left as they were on purpose.

Only the owner account and SuperBot need to be present. If a second Discord account is available
to you, use it for anything marked **[2nd account]**. If not, mark those items "needs a second
account" instead of guessing.

## The owner's two priorities — spend most of your time here

### A · Roles must be easy and intuitive to create and manage

Approach each task as a new owner would. **Find the route yourself first**, starting from `!help`,
`/help`, `!settings` or the setup card, and write down where you looked and how many clicks it
took. Use the command list at the end of this section only after you have tried on your own, and
say so when you needed it.

1. Create one role with a colour. Then create three roles at once (bulk). Rename one, change its
   colour, delete one.
2. Make a **self-assign role menu** (members pick roles from a menu), with at least two roles and a
   max of one pick.
3. **Reaction roles, three ways**: (a) right-click a message → **Apps → Add reaction role**;
   (b) type `!reactroles` with no arguments and use the message picker; (c) `!reactionroles`.
   Confirm that reacting grants the role and removing the reaction removes it. **[2nd account]**
   for a non-owner member.
4. **Automatic roles**: a role unlocked at an XP level, a role unlocked after N days in the
   server, a role given on join (if offered), and a temporary role that expires (`!temprole`).
   Did the screens explain what each kind is before asking for input?
5. Role hierarchy: give the bot a task involving a role above its own. Is the error plain and does
   it tell you how to fix it?
6. Setup wizard: in the Staff step, use the new **Create a Staff role** button instead of leaving
   setup.
7. Grade each task: **Easy** (found it unaided, clear wording) / **OK** (found it, but confusing) /
   **Hard** (needed the list below, or something failed). Give the clicks and any jargon you saw.

Commands that exist (check these only after trying unaided): `!roles` (Role Hub: Create · Manage ·
XP Roles · Time Roles · Reaction Roles · Diagnostics), `!rolemenu`, `!rolecreator`, `!createrole`,
`!deleterole`, `!roleinfo`, `!assignroles`, `!rolesettings`, `!reactroles` / `!reactionroles`,
`!listreactroles`, `!removereactrole`, `!temprole`, `!temproles`.

### B · Every setting must be easy to find, from `!settings` especially

1. Starting **only** from `!settings`, try to reach and change one setting in each area: logging
   destinations, automod, prohibited words, security / raid, welcome, counters, XP and its
   announce channel, tickets, counting, word chain, starboard, AI, image moderation, role settings.
   Record for each: found from `!settings`? (yes / no / only through a feature command), number of
   clicks, and whether the page explained the setting in plain words.
2. Each feature summary that used to say "Configure in !settings" should now have a **⚙️ Change
   settings** button. Check that none of these routes loop back on themselves (last time: Server
   Security → Open Panel → "configure it in Settings").
3. Change a setting in `!settings`, then open that feature's own command (e.g. `!counters`,
   `!welcome`) and check that it shows the new value. Then do it the other way round.
4. Note any internal words shown to you as an owner (last time: `legacy_kv`, scalar, schema, cog,
   guild ID).
5. Is there one obvious place to start? Compare the join card, `!setup`, `/setup-advanced`,
   `/setup-status` and `!servermanagement`. They should now all report the same
   **"N of 6 essentials"**. Do they?

## Re-check the fixes from your last report

For each item give **Fixed / Not fixed / Partly / Couldn't test**, with a message link.

| Last report | What should happen now |
|---|---|
| 1 · Private edits reach an open log | Logs created by setup are staff-only. Edit a message in a private channel: if the log's audience couldn't see that channel, the log shows that an edit happened but **not** the text. If you point a log at a public channel, you get a warning. SuperBot's own cleanup deletes are not logged. |
| 2 · Mod-log visible to @everyone | Use **View Server As Role → @everyone**: #mod-log and #server-log are not visible. |
| 3 · AI talks over commands and games | With both AI flags on: no AI reply to `!poll …`, `!remind 2 test`, `!fish`, numbers in #counting, words in a word-chain channel, or messages inside an open ticket. |
| 4 · AI looks ready but stays silent | Turn on both AI flags, **don't** pick a provider, reach level 2 and mention the bot. It should answer. `!ai status` should name the provider that actually answers. |
| 5 · Setup contradicts itself | After setup, Check my setup, Server Management and `/setup-status` agree, and the help desk counts. |
| 6 · `!deathmatch` errors | Bare `!deathmatch` opens the panel. Fight Bot to the end: does "This interaction failed" still appear? We couldn't reproduce it. |
| 7 · AI claims a ticket exists | The AI offer no longer says a ticket was created before you press the button. |
| 8 · `!help ticket add` dead end | `!help ticket add` shows usage. `!ticket add` on someone who already has access says so. `!ticket remove` on the opener is refused. |
| 9 · Farm stays at 0 eggs | New `!farm` with one hen, leave it 10+ minutes, Collect. At 12/hour you should get about 2. |
| 10 · Dex button errors | `!creatures` → Catch → Dex button works. |
| Missing aliases | `!economy`, `!counting`, `!wordchain`, `!setupstatus` work. |
| Counters | The picker now offers voice channels. |
| Duplicate audit entries | One #mod-log card per automod action, one activity entry per reaction-role grant/removal. |
| Transcripts | The ticket transcript shows `@Staff`, not a raw `<@&…>` mention. |
| Tickets before setup | `!ticketpanel` in a server where tickets aren't set up refuses and tells you to run `!ticketsetup` first. |

## New since last time

- **Image moderation** (`!imagemod`): it's off by default. The page should say whether it's Off /
  On but every category off / Active. Press **🔎 Test image scanning** and quote the reply exactly.
  The bot's OpenAI key was refused for moderation at the time of writing, so a "❌ OpenAI refused
  the bot's key (HTTP 403)" reply is expected unless the owner has fixed it. If the test passes,
  turn it on and post one ordinary photo or screenshot to confirm it isn't removed. **Do not upload
  sexual, violent or hateful images to test it.**
- **Ticket privacy (optional, do it last):** in Server Settings → Roles → SuperBot, turn off
  Administrator and Manage Roles, leave Manage Channels on, and open a ticket. Expected: no
  half-private ticket channel is left behind, and the bot tells you which permissions it needs.
  **Restore the permissions afterwards.**
- **[2nd account]** A non-staff member opens a ticket, staff use `!ticket add` on a member who
  can't see it yet, and that member can then see it.

## Anything else

If you have time left, look for anything else a new owner would trip over: wording, dead ends,
replies that contradict each other, slash commands you'd expect but can't find. Same standard as
last time.

## Rules

- Don't change any other server. Don't use global admin actions (Reload All, log level, data
  ingestion, resets). Don't send real invites, make purchases or play for real money.
- Make no code changes. Keep the new server and its evidence when you're done.

## Report format

Same as last time: a short verdict first, then **problems ranked worst first** (steps to
reproduce + message link + what you saw), then:

1. **Roles scorecard**: task · Easy/OK/Hard · clicks · where you looked first · notes.
2. **Settings findability table**: area · reachable from `!settings`? · clicks · plain wording? ·
   notes.
3. **Fix re-check table**: the rows above, with Fixed / Not fixed / Partly / Couldn't test.
4. What you couldn't test and why.

Mark anything you inferred rather than saw as inferred.
