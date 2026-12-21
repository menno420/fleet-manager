# SuperBot re-check — ChatGPT prompt (2026-12-22)

> **Status:** `reference` · paste-ready, written 2026-12-21 after sb #2489–#2492 landed (each
> deploy read healthy). Linked from `docs/repos/superbot/README.md` (re-test findings thread).
> Model: [`2026-12-21-superbot-retest-chatgpt.md`](2026-12-21-superbot-retest-chatgpt.md).
>
> Paste everything below the line into ChatGPT (Work / agent with Discord open).

---

You re-tested **SuperBot** (Discord bot, client ID `1403818430758654132`) on 21 December 2026 in
the server **"SuperBot Test 2026-12-21"** and wrote a report. Four updates have since gone live to
fix it. Please check those fixes **in the same server** (it still has your roles, word filter,
counting channel and apple chain), then write a short report.

Only the owner account and SuperBot need to be present. Anything marked **[2nd account]** needs a
second Discord account. If you don't have one, write "needs a second account" instead of guessing.

## Before you start

Your owner account was given Sunset and Forest during the last test. **Remove every role from your
own account first** (Server Settings → Members → you), so the role checks start the way a new owner
starts.

## 1 · Roles (the owner's first priority)

Find each route yourself first, starting from `!roles` or `!help`. Write down where you looked and
how many clicks it took.

1. **Owner with no role:** `!roles` → **🗂️ Manage** → **✏️ Edit Role** should list your own roles
   (Ocean, Forest, Sunset, Spare, Regular, Staff). Rename one. Then **🗑️ Delete Role**: delete one.
   The confirmation message should lose its buttons once you confirm.
2. **Why a role is missing:** if a picker leaves a role out, it should say how many it left out,
   why (e.g. above SuperBot's role, or an integration role), and what to do about it.
3. **Self-assign:** `!roles` should show **🧾 Self-Roles**. Build a menu with two roles and a
   max of one pick. `!rolemenu` should open the same builder directly.
4. **Temporary roles:** `!roles` → **⏳ Temp Roles**. Give yourself Sunset for 30 minutes with the
   buttons; no command needed.
5. **Re-granted role survives expiry:** give yourself Spare for 2 minutes with ⏳ Temp Roles. Then,
   before it expires, pick Spare in your one-pick self-role menu. Wait at least 7 minutes. Spare
   should still be on you.
6. **Diagnostics:** `!roles` → **🔧 Diagnostics**. "Time roles" should count only roles with a
   day rule (your 3-day rule). It should no longer say "Time Thresholds 1" beside "no time-based
   roles configured".
7. **Small ones:**
   - `!help assignroles` shows help;
   - `!temprole <you> 1m SuperBot` explains it can't give an integration role and what to do
     instead;
   - in the reaction-role message picker, your own `!reactroles` command message is not offered.

## 2 · Settings and logging

1. `!settings` → **Server Logging**: point the Mod channel at a channel everyone can read (e.g.
   #general). Check that:
   - the save reply warns you and tells you how to make the channel staff-only;
   - the Server Logging page marks that slot "everyone can read this";
   - **Missing channels & roles** lists it.

   **Then set it back to #mod-log.**
2. Open a few edit forms (any number, any channel, any on/off setting). Note any internal words
   you still see. Last time you saw `logging.mod_channel`-style paths, "unbound", "KV",
   "coercion", "schema" and "process-local".
3. Starting only from `!settings`, find:
   - **prohibited words** (they should be under Cleanup → **Prohibited words**);
   - the **Starboard** (the Community entry should name it).

   The Logging page's cleanup line should say "(not set — uses the mod channel)" instead of
   showing #mod-log while Settings says "not set".

## 3 · AI

1. `!ai status` should lead with **Replies here use**, naming one provider and where it comes from
   (e.g. "anthropic (from the bot's reply routing)"). `!ai readiness` should name the same one.
   `!settings` → AI Platform → Default provider should say "not set — follows the bot: …", not
   "deterministic (default)". Quote all three.
2. Mention: **"@SuperBot how do you get a degree 100 paragon?"**. Expected: a real answer about
   paragon power, 200,000 power for Degree 100, and where power comes from (pops, cash, extra tier
   5s, totems), not "I drafted an answer… held it back". Quote it.

## 4 · Small fixes

1. In #counting, type `!counting`. The manager should open. Then check #mod-log: the message
   should **not** be recorded as a wrong count, and the count should be unchanged.
2. `!wordchain` → Word chains → **➕ Create Chain**: the form should say before you submit that
   the channel will accept only that word. After you create one, the manager should list it
   without pressing Refresh. Delete it afterwards.
3. `!setup`: in step 3 (moderators) pick or create the Staff role and save. Skip to step 7 (help
   desk): Staff should already be picked. Then open `/setup-advanced`, close it without choosing
   anything, and run `/setup-status`. It should read in plain words ("Started, not finished",
   current step "advanced editor open — choosing how much to set up"), not `in_progress` /
   `depth`.

## Rules

- Don't change any other server. Don't use global admin actions (Reload All, log level, data
  ingestion, resets). Don't send real invites, make purchases or play for real money.
- Image moderation still needs the owner's OpenAI key fix. Leave it off and don't upload images.
- Make no code changes. Keep the server and its evidence.

## Report format

Short verdict first. Then:

1. A table: check · **Fixed / Not fixed / Partly / Couldn't test** · message link · what you saw.
2. Problems ranked worst first: steps, message link, what you saw.
3. What you couldn't test and why.

Mark anything you inferred rather than saw as inferred.
