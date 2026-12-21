# 2026-12-21 — superbot: tickets fail closed; image moderation activates (record only)

> **Status:** `complete`

- **📊 Model:** opus-5 · high · docs-only
- **📍 Venue:** cloud-container
- **🔗 Session:** [session_01QRypXZbCchTkRD6TwHVYxM](https://claude.ai/code/session_01QRypXZbCchTkRD6TwHVYxM) · "SuperBot ChatGPT test issues"

## Mission

Owner, live: *"find out if the tickets work easily and also the image automod, it should be
activated properly"*.

💡 Session idea: a boot-time image-moderation self-test logged once per deploy (no server data,
just the generated image), so a refused key shows up in the deploy log instead of only when an
admin presses the button.

## Previous-session review

The previous record (`2026-12-21-superbot-settings-reach-all.md`) stands. This session's change
to `!imagemod` builds on that PR's ⚙️ Change settings button (`settings_entry_view`); the test
button is added to the same view.

## What happened

The work is in superbot sb #2488; details are in that repo's
`.sessions/2026-12-21-tickets-imagemod-activation.md`. This repo gets one thread entry in
`docs/repos/superbot/README.md`.

## Outcome

Merged on green CI. Railway deploy `1b15706d`: SUCCESS, 60 cogs loaded, no tracebacks. Codex was
clean on a9acae9 and on the final head 491129d. Open: whether production's OpenAI key may call
moderation. The owner can settle that with the 🔎 button in Discord. This record PR is docs-only,
so no Codex round ([D-0019]).

## Correction (same session, after merge)

The Outcome's open question is answered: production's key is the same key as the container's
(sha256 compare, value never printed), and moderation returns `403` for text and image input.
The thread entry in `docs/repos/superbot/README.md` now says so; the earlier line calling the
production key "a separate value" was wrong.
