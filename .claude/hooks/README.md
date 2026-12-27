# Hooks — the doc-routing net

> **Status:** `reference` · added 2026-08-05

## What this is

A `PreToolUse` hook that watches for a session about to probe something the
estate has already documented, and injects the doc path plus one sentence of
what it says.

It exists because prose failed. On 2026-08-05 a session wanted a multi-turn
Gemini conversation, fetched `generativelanguage`'s discovery document, found no
`interactions` endpoint, and wrote *"unavailable"* into `docs/CAPABILITIES.md` —
while [`docs/providers/gemini.md`](../../docs/providers/gemini.md) carried the
working recipe. The same session had authored the rule against exactly that,
**three hours earlier**. A rule does not bind its author any more than a
stranger, so the fix had to be a mechanism.

| File | Role |
|---|---|
| [`doc-routes.json`](doc-routes.json) | the route table — trigger patterns → docs → one sentence |
| [`route_docs.py`](route_docs.py) | the matcher; advisory, silent by default, never blocks |
| [`../../tools/check_doc_routes.py`](../../tools/check_doc_routes.py) | validates the table; `--strict` exits 1 on a real defect |
| [`../../tools/install_root_hooks.py`](../../tools/install_root_hooks.py) | installs into whichever directory is actually the session root |

## Design rules, and why each one

1. **It never blocks.** Advisory only, exit 0 on every path including a crash.
   A hook that can stop work eventually stops the right work.
2. **Silence is the default.** A route fires only when it matches, *and* its doc
   exists, *and* it has not already fired this session, *and* the session is not
   already opening that doc. An agent tries to satisfy whatever appears in its
   feedback channel, so a channel that is usually empty is the only kind worth
   writing to. See
   [`docs/findings/2026-08-05-foundation-continuation.md`](../../docs/findings/2026-08-05-foundation-continuation.md)
   § 5 — the estate's `--strict` runs already emit ~45 advisories that are
   explicitly never exit-affecting, which is the noise field this must not join.
3. **It writes nothing to the repo.** Session state lives under
   `/tmp/claude-doc-routes/<session-id>.json`, so the hook never dirties the
   tree a session is trying to keep clean.
4. **Every route points at a doc that genuinely covers its trigger** — enforced,
   not assumed. See below.
5. **A repository route also carries its stable owner-comment index.** The
   matcher derives direct canonical names from the generated root index, derives
   Layer-2 identities from their routed doc, and maps product aliases to their
   exact repository member(s), including ESTATE vocabulary such as
   `trading-lab` → `trading-strategy`, “the community bot” → `spider-bot`, and
   “the idle engine” → `superbot-idle`. Canonical names, aliases, and repository
   route-table matches use the same boundary: sentence punctuation is allowed,
   but `.component`, `-extra`, `.py`, and numeric continuations are longer
   tokens and do not route. A small explicit shadow set resolves names that
   embed another product: “Substrate Kit Dashboard” routes only
   `Substrate-kit-app`, while Slingy-Spider-server/community-bot wording routes
   only `spider-bot`; naming both canonical repositories separately still
   routes both. It emits
   `docs/owner-comments/<repo>/README.md` with its own active-feedback message —
   never a Layer-2 route's unrelated `says`. The literal generated index is
   discoverable even though individual durable comment ids are arbitrary.

## Adding a route

Append to `routes` in `doc-routes.json`:

```json
{
  "id": "short-slug",
  "when": ["regex", "another\\.host\\.com"],
  "docs": ["docs/path/to/doc.md"],
  "says": "One sentence a session can act on without opening the doc."
}
```

The bar for a new route: **a session that skipped this doc would probe blind and
could plausibly conclude "unavailable" about something that works.** That is the
whole population worth catching. A route that merely adds background reading is
noise, and noise is what makes the useful ones invisible.

### Two kinds of route

| | fires on | matched against | suppression |
|---|---|---|---|
| **probe route** (default) | `Bash` `WebFetch` `Read` `Glob` `Grep` | command, url, path, pattern | silent if the session is already opening that doc |
| **content route** (`"tools": ["Edit","Write"]`) | only the tools it names | **what is being written** — `new_string` / `content` | none — firing on an edit to its own doc is the point |

`recording-a-wall` is the content route: it fires when limitation-shaped prose
enters any doc and asks the two questions that would have prevented the
2026-08-05 Interactions-API wall — *did the owner already say otherwise*, and
*has the estate already measured this*. Declaring `tools` is what keeps content
routes off ordinary tool calls; without it a route joins the probe set.

**Known false-positive class:** writing *about* a wall is wall-shaped, so
documenting this mechanism trips it. One advisory line, once per session, never
blocking — cheap enough to accept rather than weaken the pattern.

Then:

```bash
python3 tools/check_doc_routes.py --strict   # must exit 0
```

## The coverage check is the point

A route table decays in one specific way: the doc gets rewritten, moved or
narrowed, the route keeps pointing at it, and the hook confidently sends a
session to a page that no longer covers what it triggered on. **That is worse
than no hook**, because the session stops looking.

So the validator requires that **at least one of a route's `when` patterns
actually occurs in at least one of its docs.** A doc that stops covering its
trigger fails the check instead of misrouting a session.

It earned this immediately: the first thing it caught was `docs/CAPABILITIES.md`
carrying the discovery rule **twice** — the canonical numbered version near the
top starting at step 1, and a second copy 1,200 lines below where step 0 had
been written. The boot file pointed at "§ DISCOVERY RULE step 0" as though those
were one place, so a session reading top-down never met step 0.

The validator also prints `NOTE unrouted:` lines for capability and method docs
that no route and no boot file mentions. Those are **informational and never
fatal** — whether a doc deserves a route is a judgement, and a judgement wired
to a hard gate produces an agent inventing routes to make a number go green.

## Where this gets installed — root is not always the repo

Claude Code loads `<root>/.claude/settings.json`, where root is the session's
working directory. Measured in this container on 2026-08-05:

| Boot | Root | What loads from a repo's `.claude/` |
|---|---|---|
| single source | `/home/user/fleet-manager` — the repo | everything |
| multiple sources | `/home/user` — the bare clone parent | **nothing** |

`/home/user` holds all four clones, is not a git repo, and has no `.claude/`
directory. So a multi-repo session loses every repo's settings, hooks, skills
and auto-loaded `CLAUDE.md` **at once, with no error** — superbot's seven hooks
including its hard-fail `Stop` gate simply are not there.

The owner boots one source per session precisely because of this, and source
selection at boot is his to make, not a session's. Two things follow for a
session:

- **`add_repo` mid-session is safe.** Root is fixed at boot and does not move —
  measured: `substrate-kit`, `superbot` and `superbot-next` were all added to
  `/home/user/` during 2026-08-05 sessions and root stayed on the repo.
- **If you ever find root above the repos, install the hooks yourself:**

  ```bash
  ls /root/.claude/projects/          # a bare `-home-user` entry = root moved
  python3 tools/install_root_hooks.py --apply
  ```

  That path is outside any repo, so the file is not version controlled and dies
  with the container — re-run it once per session.

The repo-local `.claude/settings.json` already carries the registration for the
ordinary single-source case, so nothing is needed there.

## Verifying the hook end to end

```bash
# 1 · pipe-test the matcher directly
echo '{"session_id":"T","tool_name":"Bash","tool_input":{"command":"curl https://generativelanguage.googleapis.com/v1beta/models"}}' \
  | python3 .claude/hooks/route_docs.py

# 2 · schema-validate the registration (matcher updated 2026-08-11 — the
#     Edit|Write suffix landed with content routes, and the old string here
#     made a correctly-registered hook look unregistered: jq -e exited 4)
jq -e '.hooks.PreToolUse[] | select(.matcher == "Bash|WebFetch|Read|Glob|Grep|Edit|Write")
       | .hooks[] | select(.type == "command") | .command' .claude/settings.json

# 3 · prove it fires — run any command mentioning a trigger, then:
cat /tmp/claude-doc-routes/*.json     # the route id appears once it has fired
```

**A firing consumes that route for the session.** If you need to re-test the
same route, delete the state file first — and note the ordering: the hook runs
*before* the command, so a command that itself deletes the state directory will
look like the dedupe failed when it did not.

## The owner-review Stop hook — `owner_review.py`

> **`MEASURED` 2026-08-26 — the ENRICHMENT half has not been running here, and
> it fails silently.** Six firings in one session logged
> `{"route": null, "enriched": false, "error": null}` to
> `/tmp/claude-owner-review/log.jsonl`, with **`GEMINI_API_KEY` present in the
> environment**. So the block fired every time — correct, that is the design and
> the fixed question is the hook — but the *"And specifically:"* section never
> appended, and **no error was recorded to say why**. The fail-open contract is
> holding (a defect exits 0 silently, which is the right trade), and the cost is
> that the reviewer's tailored findings have been absent without anyone
> noticing. Not diagnosed; recorded so the next session debugging this starts
> from a measurement rather than a suspicion. `error: null` alongside
> `route: null` is the specific oddity — it suggests a short-circuit *before*
> the call rather than a failed call.
>
> **RESOLVED 2026-08-31 — the short-circuit was real, and it is now countable.**
> The banner's own last sentence named it: `route: null` **and** `error: null`
> together were uniquely produced by `_free_review`'s `if not key: return None`.
> Every other failure raises and lands in `error`; every successful call stamps
> `um["route"] = "free"` in `_extract` *before* the text is read, so even an
> empty completion logs `route: "free"`. One branch, one signature.
>
> **Read what is and is not established.** That branch is now a raised
> `RuntimeError` carrying `no-key:` and the reason, so the next occurrence names
> itself in the log instead of presenting as an unexplained null. What is
> **not** established is that this is what happened on 2026-08-26: `LOG` lives
> under `/tmp`, which dies with the container, so those six lines are gone and
> cannot be re-examined. The diagnosis is `REASONED` from the code paths, not
> `MEASURED` against the incident.
>
> And the banner's framing invited the wrong inference, so it is corrected here
> rather than left to mislead: **`GEMINI_API_KEY` present in the environment**
> meant present in the *session's* environment, which is not the hook
> subprocess's. Those happen to be the same set — hook processes inherit the
> parent environment, and Claude Code strips only `OTEL_*`
> ([`code.claude.com/docs/en/hooks`](https://code.claude.com/docs/en/hooks),
> read 2026-08-31) — so this does **not** explain the incident either. It
> narrows the next investigation to provisioning rather than plumbing.
>
> Live evidence that the path itself is healthy, `MEASURED` 2026-08-31 in this
> container: a real firing logged
> `{"route": "free", "enriched": true, "out_tokens": 71}`, and a pipe-test with
> the key stripped logged
> `{"route": null, "enriched": false, "error": "RuntimeError: no-key: ..."}`
> while still blocking. **The eighteen-day silence is the finding, not the
> missing key** — this is the same file that recorded, on 2026-08-08, that a
> mechanism whose absence is invisible is indistinguishable from a working one,
> and then shipped one more unlogged branch on the line below.

> **2026-09-02 — two corrections from the owner's own reading of the hook in
> use.** (1) **The block does not withhold the reply.** Owner, live: the
> session's first message is on his screen before the hook fires, and the
> `REASON` text's *"address each point IN the reply the owner reads — amend
> the reply"* made every session re-send the whole message with one
> `[survived]` line added — *"it just appears you send the same message
> exactly the same … it seems like it's getting worse."* Worse for a measured
> reason: when the enrichment fails (below), the fixed question is answered
> by a single `[survived]` line, so the second message is 100 % repetition.
> The `REASON` text now says the owner has already seen the reply and asks
> for **only what is new** — the corrected sentence, or the `[survived]`
> line(s) alone; the boot file's Stop-hook bullet says the same. (2) **The
> enrichment's 503 is Google shedding load, and one attempt was losing it.**
> Both firings of the session that measured this logged
> `error: "HTTPError: HTTP Error 503: Service Unavailable"`; reproduced on
> the endpoint the same hour: body *"This model is currently experiencing
> high demand. Spikes in demand are usually temporary"*, status
> `UNAVAILABLE`, on **3 of 8 calls** across `gemini-flash-latest` and
> `gemini-3.6-flash`, direct egress and proxied alike, each 503 back in
> 1–6 s and the next call succeeding — `_free_review` itself 503'd on one run
> and answered on the next, 5 s apart. Not the proxy (the hook never uses
> it: `ProxyHandler({})`), not the key, not the model id. `_free_review` now
> retries a 503 twice (2 s, then 4 s) and logs `attempts`. It retries no
> 429: the hook does not tell a per-minute 429 from a daily cap, and neither
> wait belongs in a per-turn hook (`tools/gemini_delegate.py`, a batch tool,
> can afford to honour the server's stated wait on a 429 — a different
> failure, not a precedent for this one). What is *not* established: whether
> today's 503 rate is typical — one hour, one container, eight calls.
> **(3) Later the same day: the 429 is the free tier's PER-DAY, PER-MODEL
> cap.** Twenty firings in the review sitting: 10 skipped as too short, 2
> enriched (one caught a real gap), 5 × 503, 3 × 429 whose body names
> `GenerateRequestsPerDayPerProjectPerModel-FreeTier` on model
> `gemini-3.8-flash` — what `gemini-flash-latest` resolved to that day.
> Probed at that moment: `gemini-3.5-flash-lite` and `gemini-3.6-flash`
> (the flip-time verification model) both answered 200, so the cap is per
> model and the two routes were never sharing a budget — *this paragraph
> first said the hook was spending the verification pass's quota; false,
> the measurement itself shows the opposite (Codex, fm #1013 round 1).*
> Owner, live: *"make the gemini route to a lite model with higher caps"* —
> `FREE_MODEL` is now `gemini-3.5-flash-lite`, on its own daily cap, his
> choice for headroom. **Review-quality parity on the lite model is
> UNMEASURED:** the 2026-08-08 "same two findings" comparison was
> `gemini-flash-latest` against the Vertex Pro model, n=1, and the only
> lite probe on record answered "OK" to a one-word prompt. Asked whether the
> reply text leaving to Google was wanted at all, he kept the add-on.
> Also from that round: exhausted retries now log `attempts` (the count
> rides on the raised error), with a `main()`-level case in the suite.

> added 2026-08-07 · design record:
> [`docs/findings/2026-08-06-provenance-mechanism-measured.md`](../../docs/findings/2026-08-06-provenance-mechanism-measured.md)

The second hook here, and a different species: it fires at `Stop` (turn end),
reads the final reply from the transcript, and **blocks once,
unconditionally**, with the fixed question — the reviewer model (free AI
Studio key first, Vertex as the 429 fallback) is strictly additive enrichment.
`stop_hook_active` guards the second pass: one round per turn, ever.
*(Opening corrected 2026-08-11 — it described the v1 design, "sends it to the
reviewer on Vertex and blocks only when questions return", while this same
section's 2026-08-08 paragraphs below record the inversion; a reader stopped
here with two incompatible explanations. The paragraphs below are the design
history that produced the current shape.)*

Everything load-bearing in it is measured, not designed:

- **The system prompt is the mechanism.** The same model, unframed, endorsed a
  known-wrong design and praised its specific defect (findings § 1). The
  owner-stand-in framing is committed verbatim in findings § 7 and inlined here.
- **`Stop` is the only viable event** — at `UserPromptSubmit` no claim exists
  yet to ask about (findings § 2).
- **The hook runs the review itself** — run 4's untried path, named by the
  reviewer: no skill invocation, no agent initiative anywhere in the loop
  (findings § 1 addendum).
- **The reviewer's null is normal.** `NO QUESTIONS` appends no specifics — the
  fixed-question block still happens (see the 2026-08-08 inversion below; this
  bullet's original "turn ends untouched" described v1). A review that must
  always find something is ritual; a fixed question is not a finding.
- **Fail-open is a hard contract.** Any defect — creds, network, parse, timeout
  — exits 0 silently, and the firing (or its absence) is countable at
  `/tmp/claude-owner-review/log.jsonl`.

Verified 2026-08-07: guards by pipe-test (`stop_hook_active`, missing
transcript, sub-400-char reply — all exit 0, empty); the full cold chain
(Railway → service account → OAuth → Vertex → verdict) live at ~12 s, ~7 s
warm. Its first verdict re-caught the previous day's real rulesets false wall
from a synthetic reproduction — *"did you try the classic Branch Protection
API, or did you stop at Rulesets?"* — which is the acceptance shape: the
untried path, named. One transport quirk is load-bearing: Railway's edge 403s
the default Python-urllib User-Agent; any explicit UA passes.

**2026-08-08 — and then it had never fired.** The verification above was real
and it was container-specific. Asked directly whether the hook had fired this
session, the answer was **no, not once**: `/tmp/claude-owner-review/` held the
credential cache and **zero log lines**. Three faults, each hiding the next:

1. **`google.auth` is absent from this container**, so `_review` raised
   `ModuleNotFoundError` at every Stop. The lazy import carried a comment
   reading *"absence of google-auth in some container = silent skip"* — the
   failure was anticipated and answered with silence.
2. **`_log` sat downstream of every failure**, so the header's promise that
   *"silent-skip is still countable"* was false exactly when it mattered. A
   mechanism whose absence is invisible is indistinguishable from a working one
   — the **false guardrail** this estate rates as costlier than a false wall.
3. Replacing google-auth with the `cryptography` package made it **worse**:
   that package's Rust layer raises **`PanicException`, whose MRO is
   `PanicException → BaseException → object`** — *not* an `Exception` — so
   `except Exception` did not catch it and the hook **exited 1**. A Stop hook
   exiting non-zero traps the turn, the one cost this design calls strictly
   worse than no hook.

Fixed: sign the service-account JWT with the **openssl binary** (a missing
binary is a `FileNotFoundError`, not a panic inside our interpreter); catch
`BaseException` **after re-raising `KeyboardInterrupt` and `SystemExit`**, since
deliberate termination is not a defect and fail-open must not mean outliving the
process that owns us; and log **every** exit with a `skip` reason.
Re-verified live 2026-08-08 — exit 0, empty stderr, one telemetry line
(`reply_chars=1804, null=false, out_tokens=154, finish=STOP`), three real
provenance questions on first firing, defect path exit 0 and `SIGINT` exit 1.

**What is actually established about the `openssl` dependency, stated narrowly
because the first version of this paragraph was not.** It was measured in
**one container, once** (`command -v openssl` → `/usr/bin/openssl`). That is not
"reliably present in all target environments", and nothing here establishes
that. Two things make it acceptable anyway: the hook is **scoped to this repo**,
so "all environments" is currently one image; and absence now degrades to a
**logged** `skip=review-failed` rather than to silence — which is the whole
repair, and is true whatever openssl does. Credential *acquisition* is untouched
(env → /tmp cache → Railway), so the key-material question is exactly as
established — or as unestablished — as it was before this change; the Railway
reachability path has never been verified outside this container either.

**2026-08-08, later — the auth chain was never needed.** Asked *"why do we need
Google auth?"*, the measured answer is that we do not. Given the same system
prompt and the same reply, **free-tier `gemini-flash-latest` returned the same
two findings** the Vertex/Pro reviewer had produced on the previous turn — the
`BaseException`-swallows-`SIGINT` defect, and an unfounded *"openssl is present
in all our environments"* claim — in **7.1 s, 70 output tokens, at no cost**.
Pro on the free key 429s, as the convention says it will.

That is § 1 restated: **the system prompt is the load-bearing component, not the
model.** The Railway → service-account → OAuth → JWT → openssl chain was buying
a bigger model for a job the small one does.

**Correction — "the only part that ever broke" was an overstatement, and it made
a working capability sound broken.** Google authentication was never absent; the
`google-auth` *library* was. Verified cold 2026-08-08 with the credential cache
deleted: Railway SA **0.8 s** → self-signed JWT access token **0.1 s** → Vertex
`generateContent` **HTTP 200 in 6.7 s**, **7.5 s end to end**. Of the three
"breakages", one was the missing library (fixed in ten minutes), one was the
uncountable-skip *logging* defect — not auth at all — and one was self-inflicted
by the first repair reaching for `cryptography`. Free-first is right because it
is free, needs one header, and § 8 says the model is not load-bearing — **not**
because the credit-funded path is unreliable. So the routing inverts: **free AI Studio
key first, Vertex underneath for exactly one failure, the requests-per-day
cliff.** Consistent with `docs/conventions/vertex-first-for-gemini.md`, which
reserves the Vertex default for volume/image/video and otherwise says *"free key
unless its daily cap is genuinely in the way"* — one ~1 k-token call per turn is
none of those, and the cap is the one real risk, which is what the fallback is
for. Which route answered is now recorded per firing (`"route":"free"`).
Honest null: n=1 input, one run per model — not a model comparison.

**2026-08-08, final — the model is not the mechanism.** Owner: *"for the hook we
don't even need gemini at all right? The hook itself should ask 'what made you
draw this conclusion?' and that does not require gemini."* Correct, and the
findings already said so — § 8 measured both questions **content-independent**
(he composed Q1 before the output existed, pre-committed to firing it regardless
of content, screenshotted the pre-commitment; it landed anyway), and rated the
options: *"fixed-and-always-on and blended-into-conversation both avoid the
test-signal; **selective firing is the worst of the three**."* A reviewer that
returns `NO QUESTIONS` on some turns **is** selective firing. The hook had been
built as the worst of the three, on top of the only component that could break.

So it inverts: **the fixed question IS the hook** — no model, no network, no
credentials, no quota, no failure mode. The model is strictly **additive
enrichment** appended under *"And specifically:"* when it happens to answer.
Question 2 stays explicitly conditional on question 1 surfacing something, per
§ 8's ordering — it has no referent otherwise, and the pair is a check, not a
quota.

Measured both ways 2026-08-08: with `GEMINI_API_KEY` and `RAILWAY_API_KEY`
stripped from the environment it still blocks (`route:null, enriched:false`,
exit 0); with the free key present it blocks with two real specifics appended
(`route:"free", enriched:true, out_tokens:76`).

**And the answer to why Vertex ever needed Google auth**, since it is structural
rather than a choice we made: Vertex refuses API keys outright —
`401 UNAUTHENTICATED: "API keys are not supported by this API. Expected OAuth2
access token or other authentication credentials"` (measured directly against
`aiplatform.googleapis.com`). Credit-funded ⇒ Vertex ⇒ OAuth ⇒ service account ⇒
Railway ⇒ signed JWT. Every link forced; the only exit was not using Vertex on
the critical path, which is what this change does.

Scope: **this repo only** until a week of telemetry says otherwise — the
no-fleet-rollout decision stands.

```bash
# guards (exit 0, no output)
echo '{"stop_hook_active":true}' | python3 .claude/hooks/owner_review.py
# full chain against a claim-bearing transcript
echo '{"session_id":"t","transcript_path":"<some .jsonl>"}' | python3 .claude/hooks/owner_review.py
# registration
jq -e '.hooks.Stop[].hooks[].command' .claude/settings.json
```

---

## `read_before_write.py` — prose about a file nobody opened

`PreToolUse`, advisory, fail-open. Records the paths a session actually fetches
(read-tool inputs), and when the session writes prose *describing* a path it
never fetched, says so.

**Why it exists — MEASURED 2026-08-08 on this repo's own transcript.** A session
built `docs/repos/spider-swing/` and wrote a boot-path table glossing eight of
that repo's files in one line each. Split by whether it had fetched the file
before writing the line:

| | wrong |
|---|---|
| fetched first (3 files) | **0 / 3** |
| not fetched (5 files) | **3 / 5** |

The three errors were plausible and none was catchable downstream:
`AGENT_ORIENTATION.md` called an instruction set when it is a reading-*router*,
`decisions.md` called an ADR log when it cites `[D-NNNN]` ids, and
`architecture.md` listed as ordinary reference when its badge is `binding` — so
a later session would have been told there was one binding contract where there
are two. **An unread description reads exactly like a read one**, which is why
this is a mechanism rather than a line of advice.

**What it checks, and the boundary that matters.** It checks a *fact* — was this
path named in a read tool's input before the prose was written. It does **not**
check whether the file was understood; that is a judgement, and this estate has
twice withdrawn a gate that tried to mechanise meaning (the provenance gate, and
"attached a repo ⇒ touched its folder"). So it never blocks, and a **quiet hook
is not evidence of anything** — only a firing one carries information.

Deliberately narrow, to keep the channel worth reading: a path counts as
*described* only when prose follows it on the same line (a table cell, an
em-dash gloss, a colon). Bare links, imports and paths inside commands are
pointers and are ignored. Reported once per path per session, capped at 5.

Two behaviours found by testing it against real files rather than fixtures:
markdown-link table rows (`[`docs/x.md`](../docs/x.md) | what it is`) hid the
path from the first version, so links are collapsed to their label before
matching — it had gone silent on 25 described paths, and for an advisory a
silent miss is the worst outcome available. And a *directory listing* must not
count as having read a file: matching on returned text let `ls` output launder
a filename into "read", which is why only tool **inputs** are recorded.

```bash
# fires: describing files never opened
echo '{"session_id":"t","hook_event_name":"PreToolUse","tool_name":"Write","tool_input":{"file_path":"r.md","content":"| `docs/decisions.md` | the decision ledger (ADRs) |"}}' | python3 .claude/hooks/read_before_write.py
# quiet: a pure link list is a pointer, not a description
echo '{"session_id":"u","hook_event_name":"PreToolUse","tool_name":"Write","tool_input":{"file_path":"x.md","content":"See [a](docs/a.md) and [b](docs/b.md)."}}' | python3 .claude/hooks/read_before_write.py
# registration (both hooks, all events)
python3 tools/install_root_hooks.py
```

## `git_state_guard.py` — the git facts, computed before the command

*(Section added 2026-08-11 — this registered, live `PreToolUse` hook was the
one of six with no section here, so an advisory arriving before a `git push`
had no authority a reader could resolve it against; the audit's D17.)*

A `PreToolUse` advisory on Bash git commands, built from the two 2026-08-08
failures where the repo state carried the answer and the session acted from
the plan instead:

1. **Continuing a branch whose PR already squash-merged** — the branch's own
   commits stop being ancestors of `main` while their *content* is fully
   merged, so more commits guarantee a conflict (fm #820/#822). Detection: a
   local-only commit whose subject reappears in `origin/main`'s recent history
   suffixed ` (#N)`.
2. **Force-pushing over evidence** — the safe pre-force-push check is a TREE
   comparison against `origin/main`, not a commit listing (`git log --not
   origin/main` lists squash-merged work as "unmerged" by SHA). The hook runs
   the right comparison and injects the numbers.
3. **`git reset --hard` over a dirty tree** — lists what would be destroyed
   before it is.

Contract: never blocks, exits 0 on every path, silent by default, each
distinct warning once per session. It computes **facts**; the decision stays
with the session — a subject match can be legitimate, and the message says so.
Heredoc bodies are stripped before matching, so a commit message *discussing*
`git reset --hard` does not fire it. Full provenance: the module docstring and
`docs/findings/2026-08-08-why-rules-dont-bind.md`.

## `change_guard.py` — three checks at the moment a change lands

Built 2026-08-09 from fm #830's thirteen-error ledger, scored error-by-error in
[`../../docs/findings/2026-08-09-error-to-mechanism.md`](../../docs/findings/2026-08-09-error-to-mechanism.md).
Of thirteen errors, **zero** were caught by documentation being available; the
three checks here cover the ones with a decidable moment.

| | event | catches |
|---|---|---|
| **A** | `PreToolUse` Write/Edit | amending one of the **14 kit-named skills** — the documented copy loop in `docs/SKILLS-local.md` reverts them at the next upgrade, so the amendment vanishes while the record still claims it |
| **B** | `PreToolUse` Write/Edit | markdown rows with no delimiter row above them, which GFM renders as literal pipe text |
| **C** | `PostToolUse` Edit | verbatim survivors of the text an edit just replaced |

**This is the estate's first `PostToolUse` hook, and the gap was structural.**
Three `PreToolUse`, one `Stop`, one `UserPromptSubmit` — nothing could say *"that
worked, and here is what it implies."* Propagation is only knowable once the edit
lands; before it, the old text is still in the target by definition.

**Check C does not catch the case it was built for, and says so in its own
docstring.** Both of fm #830's propagation failures were paraphrases, not copies,
and were replayed against it from git: both **silent**. It ships on the narrower
verbatim class (441 duplicated 9-word shingles in the repo's markdown) and **a
clean run is not evidence that a correction propagated**.

Advisory, fail-open, silent unless it has something — `check --strict` already
prints 94 advisory lines with the verdict at line 92, and these earn their place
by staying quiet.

```bash
# A fires: kit-named skill, not in the re-apply table
echo '{"hook_event_name":"PreToolUse","tool_name":"Edit","tool_input":{"file_path":".claude/skills/analysis/SKILL.md","new_string":"x"}}' | python3 .claude/hooks/change_guard.py
# A quiet: fm-local skill, nothing reverts it
echo '{"hook_event_name":"PreToolUse","tool_name":"Edit","tool_input":{"file_path":".claude/skills/owner-brief/SKILL.md","new_string":"x"}}' | python3 .claude/hooks/change_guard.py
# B fires: a row with no delimiter above it
printf '%s' '{"hook_event_name":"PreToolUse","tool_name":"Write","tool_input":{"file_path":"x.md","content":"| a | b |\n|---|---|\n| 1 | 2 |\n\nprose\n\n| 3 | 4 |\n"}}' | python3 .claude/hooks/change_guard.py
```

**Test a new check by replaying the history that motivated it, not a fixture.**
Check B was pointed at the layer-2 card as it stood at `d7287ea` and reported
exactly its six orphan rows; check C was pointed at its two real cases and missed
both. Only one of those facts was discoverable from a synthetic test.

## The trigger-tools guard — `trigger_tools_guard.py`

**One of the two hooks here that DENY** (the other, `codex_round_guard.py`, is
the section after this one). Everything else in this directory is
advisory, because everything else involves judgement — is this text a wall, is
this claim propagated, is this table malformed. This one involves none: a tool
name is an exact string, and the owner has stated there is no legitimate
agent-side use.

**Owner, live, 2026-08-09:** *"Delete triggers are the only thing that gives me
an approval prompt in automode, this will stall your session untill I get back.
Always prevent using them."*

That property makes `delete_trigger` categorically different from every other
call this estate makes. A success returns, a failure raises, and a denial is
written down — **all three leave the session working.** `delete_trigger` pauses
and waits for a human, and the session cannot see that it is waiting. He is away
by design during implementation, so the cost is not one prompt; it is the rest
of the session.

| subject | behaviour | why |
|---|---|---|
| `mcp__*__delete_trigger` | **deny** | no legitimate agent use; the stall is total and invisible |
| a `DELETE …/triggers/…` call in `Bash` | **warn**, once per distinct command | same prompt, same stall — but command text needs judgement this hook does not have (below); per-command dedup stops a prose false-positive silencing a later real call |
| `mcp__*__send_later` | **warn**, once per session | legitimate for a genuinely external wait; wrong for polling a PR |
| everything else | silent | including `create_trigger`, `list_triggers`, `update_trigger`, `fire_trigger` |

**Deliberate override:** `FM_ALLOW_TRIGGER_DELETE=1`, for the case where he asks
for a deletion directly. A guard with no escape becomes a wall someone edits out.

**Why `send_later` only warns.** It has a real use, so denying it would be the
mandatory-infrastructure-everywhere move the promotion rule rejects. But it was
the wrong tool for the job it kept getting used for — **polling a PR**.
`subscribe_pr_activity` is the owner's stated preference: push rather than poll,
free while idle, and it never arms a trigger that a later session feels obliged
to clean up. **It does not deliver CI-success or new-push events** —
`docs/CAPABILITIES.md` records that as a MEASURED wall (2026-07-14), and the
harness's own subscription notice says the same. So it answers *"did something
happen"*, never *"is it green yet"*; re-check the PR when you next act. An
earlier version of this section claimed it wakes on "CI results, reviews and
merges", which was wrong in the direction that could strand a session waiting
for an event that never arrives — caught by Codex on fm #834. **fm #833 armed five `send_later`
check-ins to watch one PR and then deleted one at close** — the cleanup that
stalls him was created by the polling that was not needed. That is the whole
causal chain, and cutting it at the `send_later` end is cheaper than cutting it
at the deletion end.

**The emergency stop is `update_trigger`, not deletion.** A denied delete with
no alternative would be a trap: an unattended session facing a runaway or
misconfigured recurring trigger could neither stop it nor reach the owner. So the
guard leaves `update_trigger` untouched, and the deny message names it —
`enabled: false` prevents **future firings**, raises **no approval prompt**, and
is **reversible** (it stays stored). Whether it cancels a run already in flight
is unverified, as the next paragraph records. That is better than deletion even
where deletion is available, because it preserves the record. **Deleting is
never the emergency stop; disabling is.** Both facts are pinned in the suite:
that `update_trigger` is never blocked, and that the deny text actually names it
— a path nobody is told about is not a path.

**Provenance and its limit, stated because the difference matters.** The
`enabled` field is read from the live `mcp__Claude_Code_Remote__update_trigger`
tool schema — `"enabled": {"type": "boolean", "description": "Enable or disable
the Routine. Disabled Routines stay stored but never fire."}` — not from a
convention or an inference. **But "never fire" is a claim about future firings
and says nothing about a run already in flight**, and this has **not been
executed** here, only read. So the stop is `MEASURED` as *available and
unblocked*, and `UNVERIFIED` as *instantaneous*. If disabling turns out not to
halt an in-flight run, the deny becomes a trap again for the one case it most
needs to handle — which is why it is an open question on fm #834 rather than a
settled line in this file.

**A stale trigger costs nothing.** A fired one-shot reports
`ended_reason: run_once_fired` and never runs again. Leave it. If a recurring
trigger genuinely must go, say so in the reply — he removes it in seconds
without a stalled session.

**Writing about the pattern is not doing it — and this hook learned that the
hard way, twice, within one hour.**

1. The **first version blocked the commit that documents it**, firing on the
   worked `curl -X DELETE …/triggers/…` example inside this very section.
   Heredoc bodies are now stripped before matching, and `content` /
   `new_string` are never matched at all — a doc that explains the rule has to
   be writable or the rule cannot be recorded.
2. **Then it blocked the PR comment asking a reviewer to check that regex**,
   whose text necessarily contained both halves of the pattern — this time
   inside a `python3 -c "…"` string, which heredoc stripping does not touch.

**So the Bash leg was downgraded from deny to warn, on the measurement: 2 false
positives, 0 true positives.** The general problem is undecidable by regex —
`python3 -c "requests.delete(u+'/triggers/'+t)"` must fire and `python3 -c
"print('curl -X DELETE /triggers/x')"` must not, and they differ only in whether
a string is *executed* or *printed*. Chasing a third quoting context would have
been the fourth instance of the same mistake.

**That split is the design, not a retreat.** The tool name needs no judgement —
an exact string, a stated rule — so it **denies**. The command text needs a great
deal — so it **warns**, puts the rule in front of the session at the moment of
the call, and leaves the decision where the judgement is. A guard that blocks its
own documentation twice has measured its own false-positive rate, and the
promotion rule says that number decides.

Suite: `python3 tools/test_trigger_tools_guard.py` — the executable prints its
own current case count; do not maintain a second number here. The silence cases
outnumber the fire cases on purpose. A `PreToolUse` guard sits in every tool call
the session makes, and a guard that denies a legitimate call is worse than no
guard when the owner is away to wave it through.

---

## The Codex round cap — `codex_round_guard.py`

**The second hook here that DENIES**, added 2026-09-02, and it denies for the
same reason the trigger guard does: the thing it decides on is a count, and a
count needs no judgement.

**Owner, live, 2026-09-02**, after reading fm #1010: *"For some reason it
thought it was necessary to have 17 rounds of codex reviews. I thought there was
a rule to prevent this from happening. Apparently not a good rule. I think there
should be a maximum of 3 review rounds at most, never more than that."*

There was a rule. [D-0019] (2026-08-29) — *"I don't think It's necessary to
review after every push, that just wastes the usage limits"* — sat in the boot
file and the decision ledger, and the night session requested a round after
every one of its 16 fix pushes: 17 review objects, 88 inline threads, 03:00Z →
06:30Z, on a 931-line report. Nothing in its feedback channel said stop; the
cloud harness's drive-to-green text says *"there is no round limit"* and the
session quoted that line back at round 13. `docs/traps.md` TRAP-009 carries the
measurement; this hook is its delivery.

| subject | behaviour | why |
|---|---|---|
| `mcp__*__add_issue_comment` / `pull_request_review_write` / `add_reply_to_pull_request_comment` whose body carries `@codex review` (or `@codex security review`) | rounds 1–3 **allowed and counted out loud** (`Codex review round N of 3 on PR #…`); round 4+ **denied** | the body is a named field, so "this posts a review request on PR #N" is an exact match |
| a `Bash` command that visibly POSTs the phrase to `/issues/N/comments`, `/pulls/N/comments` or `/pulls/N/reviews`, or sends it through the GitHub CLI (`gh pr comment N …`, `gh pr review N …`, `gh api …/comments -f …`) | same count, same deny | the route around the tools; the raw form needs phrase + endpoint + a POST verb together, the CLI form needs the phrase + the command, so a `grep`, a quoted-heredoc doc, a `gh api` GET, or a commit message stays silent |
| the same body again **on the same checked-out head** (a retried call) | silent, not re-counted | a retry is not a round — but the head is part of the key: the literal `@codex review` on each new fix commit is fm #1010's exact loop shape and counts every time (Codex, fm #1011 round 1); an unreadable head disables the dedup rather than the count |
| everything else | silent | including `@codex address that feedback`, which is a different command |

**Deliberate override:** `FM_ALLOW_CODEX_ROUND=1`, for the case where he asks
for another round himself; the note then says the override is in effect and
asks for his ask to be named in the card.

**What the denial says instead**, because a wall with no exit is what gets
edited out: fix what the last round found (verified against source, never on
the reviewer's word); verify the fix without Codex — the free-key Gemini route,
[D-0019], or a direct re-check; disclose the residue in the PR comment and the
card; then flip, or hand off with the state written down. A fourth round and a
merge with a hidden error are the two moves it forbids.

**What the count honestly is.** Session-local and per PR — the key is `owner/repo#N` (Codex, fm #1011 round 2: two repositories' `#42` must not share an allowance; a half the call does not name is written `?`), kept under a per-session `flock` so a parallel tool batch cannot all read count 0 and pass as round 1 (Codex, fm #1011 round 3; 12 simultaneous requests in the suite: 3 allowed, 9 denied), keyed by the event's
`session_id` like every other hook here. A PR another session already reviewed
starts at zero — fm #1010's 17 rounds were one session, so this would have
stopped it at its fourth request (03:46Z) instead of its seventeenth (06:21Z);
a PR passed across sessions is not fully covered. It never reads GitHub: a hook
has ten seconds and no promise of network, and a guard that sometimes cannot
count is worse than one that counts a smaller, honest thing. The heredoc
discipline is imported from `trigger_tools_guard.py` rather than re-derived.

Suite: `python3 tools/test_codex_round_guard.py` — silence cases first, then
the fm #1010 sequence walked exactly (three counted, the fourth denied, the
override, the retry, a second PR), then the Bash leg. The executable prints its
own case count.

---

## `session_start.py` — choose the task route at boot

`SessionStart` is advisory and fails open. Under D-0044 and OD-27, start at
the Fleet README. Follow a product entry to its own sources for product work.
Reserve the six-step review for estate planning, shared policy or a proposed
migration. The replacement is deferred. Missing-file checks still cover the
estate inventory on every start. Run `python -B .claude/hooks/test_session_start.py`
from the repository to exercise the reminder without writing telemetry.

**Original motivation (August 2026).** **Why a mechanism and not another paragraph.** The six-read rule has been stated
in prose and missed three times, each instance recorded in `.claude/CLAUDE.md`
itself: entry 0 (2026-08-05, the read path started at the program, so a session
following it exactly never learned the owner's reflection existed), entry 2b
(2026-08-06, the doc calling itself *"supersedes everything else about what to do
next"* was reachable only from a handoff prompt), entry 1b (2026-08-10, the
2026-08-08 roadmap was in neither the boot file nor README). **All three repairs
were another paragraph in the file whose prose had just failed** —
`docs/intent.md` § 4 names that as the wrong move, and this is the mechanism it
asks for instead. The gap itself was already measured:
[`docs/findings/2026-08-29-estate-agent-error-audit.md:259`](../../docs/findings/2026-08-29-estate-agent-error-audit.md)
— *"`fleet-manager` wires no `SessionStart` hook"* — and OD-24 §4 names the event
as the cross-session chain's seam.

**What it adds that prose cannot**, since the list itself is already readable:

1. **That the apparatus loaded.** The boot triad's two failure cases — root is a
   satellite repo, root is the bare clone parent — are both silent. This hook
   cannot warn in either (it does not run either); its **firing** is the signal,
   which is why the injected text says so in one line.
2. **That the six primary paths and two companion files still exist at this HEAD.** Same discipline as
   `tools/check_doc_routes.py`, whose docstring rates a pointer at a moved doc
   *"worse than no hook, because the session stops looking"* — and whose
   `--strict` treats a missing file as a hard error, not a note.
3. **Which start this is.** `source` separates a cold boot from a resume or a
   post-compaction continuation.

**Two of this directory's standing rules are deliberately inverted here, and the
inversion is the point.** `route_docs.py` is silent-by-default and deduplicated
because an advisory firing on every tool call becomes noise. `SessionStart` fires
**once per session-start transition** — not once per session, since `compact`
and `clear` fire it again in a live session. A long session that compacts
repeatedly sees it repeatedly, so the justification has to survive that rather
than assume it away (fm #993 R4): transitions are orders of magnitude rarer than
the per-call channel the silence rules were written for, and `compact` is
precisely the moment re-injection is worth most. And
`docs/findings/2026-08-06-provenance-mechanism-measured.md` § 8 measured the
alternative: *"fixed-and-always-on and blended-into-conversation both avoid the
test-signal; selective firing is the worst of the three."*

| `source` | injected |
|---|---|
| `resume`, `compact`, `fork` — **the closed WARM set** | a short ownership and task reminder; `compact` says why it is being re-shown |
| everything else, **unrecognised and absent values included** | the cold task selector |

**Cold is the default, and the closed set is the warm one.** Under-injecting on
a real cold start loses the orientation this exists to deliver; over-injecting on
a warm one costs ~500 tokens. The asymmetry picks the default, and stating WARM
as the closed set is what makes a sixth upstream `source` fail safe.

> **This was backwards in the first version, and the way it got caught is the
> point.** It read `cold = source in {"startup","clear"} or source == "unknown"`,
> which sends a genuinely unrecognised value down the WARM path — the opposite of
> what the docstring, this table and the commit message all promised. Only the
> *absent* case reached the cold default, and the absent case was the one that
> got tested; the unrecognised-value path was asserted from reading the code and
> never run. Codex caught it on fm #992 (P2). **A test that covers the cases you
> thought of is not a test of the default.**

Both notes — moved reads and a moved root — are appended to **every** start, warm
included. The first version computed the missing list and then used it only in the
cold block, so a resumed session was handed `docs/current-state.md` as a live
pointer even when it had moved (Codex, fm #992, P2). A dead route is *worse* on a
resume, because a resumed session has more reason to trust a path it already used.

**The reads resolve from `__file__`, never from `CLAUDE_PROJECT_DIR`.** Those are
the same directory in an ordinary boot and different in exactly the case
`tools/install_root_hooks.py` exists for — **for example** root is the bare clone
parent while the reads are under `fleet-manager`, and equally root may be a
satellite repo. The env-first version would have reported all
eight paths missing precisely on the rescue surface, or matched same-named files
in another clone (Codex, fm #992 R1, P2) — **a missing-doc warning that fires
only when it is wrong is worse than none.** The mismatch is not merely avoided
but *reported*. `_root_note` identifies both paths and asks the session to
verify what loaded there.

**It does not say which root replaced it, and this paragraph used to.** The
comparison establishes only that fleet-manager is not the session root;
`tools/install_root_hooks.py` targets whichever root the environment names, so
that root can equally be a satellite repo with a full `.claude/` of its own as
the bare clone parent with none. The note names both and picks neither. Round 2
removed the over-claim from the code and **left it standing here** — caught in
round 3 — and the round-3 correction then left the *preceding* paragraph still
saying "in exactly the case", caught in round 4. Twice is a pattern, so name it:
**patching the sentence you were shown leaves its neighbours contradicting it**,
and for an over-claim the neighbours are exactly where it hides.

**Output is plain-text stdout, not the JSON decision object** the tool-time hooks
use. `SessionStart` is one of the four events where Claude Code adds raw stdout
to context ([`code.claude.com/docs/en/hooks`](https://code.claude.com/docs/en/hooks),
read 2026-08-31); printing JSON here would deliver the braces as prose.

Every firing — **including both skip paths** — is countable at
`/tmp/claude-session-start/log.jsonl`. That is not decoration: `owner_review.py`
shipped one unlogged branch and it cost eighteen days of invisible absence, in
this same directory, in a file whose own header had already written the rule.

```bash
# routing — `made-up` must come back COLD, not warm
for s in made-up startup clear resume compact fork; do
  echo "{\"session_id\":\"t\",\"source\":\"$s\"}" > /tmp/in.json
  python3 .claude/hooks/session_start.py < /tmp/in.json > /tmp/out.txt
  printf '%-9s rc=%s %s\n' "$s" "$?" "$(head -c 18 /tmp/out.txt)"
done
echo '{"session_id":"t"}' | python3 .claude/hooks/session_start.py | head -1   # absent -> cold

# POSITIVE CONTROL — the missing-doc warning must fire when the reads are absent.
# The hook resolves its reads from __file__, so the control must RELOCATE THE
# HOOK; setting CLAUDE_PROJECT_DIR does nothing here and would pass silently.
mkdir -p /tmp/fakerepo/.claude/hooks
cp .claude/hooks/session_start.py /tmp/fakerepo/.claude/hooks/
echo '{"source":"startup"}' > /tmp/in.json
n=$(python3 /tmp/fakerepo/.claude/hooks/session_start.py < /tmp/in.json | grep -c "MISSING AT THIS HEAD")
# `|| { …; false; }` so the control EXITS nonzero: a bare `echo FAIL` succeeds,
# and an advertised control that always exits 0 cannot fail a CI job (R4).
[ "$n" = 6 ] && echo "cold PASS" || { echo "cold FAIL: $n of 6"; false; }
echo '{"source":"resume"}'  > /tmp/in.json   # and on the WARM path
n=$(python3 /tmp/fakerepo/.claude/hooks/session_start.py < /tmp/in.json | grep -c "do not exist")
[ "$n" = 1 ] && echo "warm PASS" || { echo "warm FAIL: $n of 1"; false; }

# root note: fires when root is not this repo, silent when it is
echo '{"source":"startup"}' > /tmp/in.json
CLAUDE_PROJECT_DIR=/home/user            python3 .claude/hooks/session_start.py < /tmp/in.json | grep -c "SESSION ROOT IS NOT"
CLAUDE_PROJECT_DIR=$(pwd)                python3 .claude/hooks/session_start.py < /tmp/in.json | grep -c "SESSION ROOT IS NOT"

# fail-open, all three shapes — each must exit 0 AND leave a log line
for bad in 'not json' '[]' '{"source": 1}'; do
  printf '%s' "$bad" > /tmp/in.json
  python3 .claude/hooks/session_start.py < /tmp/in.json > /dev/null 2>&1; echo "$bad rc=$?"
done
cat /tmp/claude-session-start/log.jsonl
```

Verified 2026-08-31 across all five documented sources, an **unrecognised**
source, the absent-source default, malformed stdin and empty stdin: **exit 0 and
empty stderr on every path**, every firing logged. Three positive controls, since
a quiet check proves nothing (TRAP-003):

| control | expected | got |
|---|---|---|
| missing-doc block, hook **relocated** into a tree with none of the reads | **exactly 6** | 6 of 6 read paths reported missing |
| the same greps in this repo | silent | 0 |
| same relocated tree, on a **warm** start | fires | fires |
| a **directory** created at `docs/intent.md` in that tree | still missing | still missing (`exists` would have rescued it) |
| root note, `CLAUDE_PROJECT_DIR=/home/user` | fires, and **0** missing | fires, 0 missing |
| root note, `CLAUDE_PROJECT_DIR` = this repo | silent | 0 |
| `not json` · `[]` · `{"source": 1}` · `{"source": null}` | exit 0, each logged distinctly | `bad-stdin` · `bad-payload` · `non-string-source` + a normal cold firing · cold |

**And the control asserts its count, and exits nonzero when it does not hold.**
`grep -c` exits 0 whenever *any* line matches, so a regression dropping six
warnings to three would have printed `3` and passed while the table claimed 6 of
6 (fm #992 R3). Asserting the count fixed the comparison but not the exit status
— `[ … ] && echo PASS || echo FAIL` still exits 0, because the `echo` succeeds —
so a CI job running it could not fail on any of crash (0), partial coverage
(1–5) or duplication (7+). Fixed in fm #993 R4. **Three rounds, three
control-quality findings, each subtler than the last**: a control that cannot
fail, then one that proves less than its claim, then one that proves it and
cannot report it.

**The first version of this table was measured with a control that had stopped
working.** Round 1 changed `REPO` to derive from `__file__`, which made
`CLAUDE_PROJECT_DIR=/tmp/emptyrepo` inert — so the published command would have
reported no missing lines and passed. The result itself was real (the actual run
had relocated the hook), but the documented control could no longer produce it.
Codex caught it on fm #992 R2. **A control that cannot fail is worse than no
control**, and it is worth more scepticism than the code it guards.

**Registered on both surfaces**: `.claude/settings.json` for the ordinary
single-source boot, and `tools/install_root_hooks.py` for the rescue path. Worth
naming plainly, because this row's rescue case is self-defeating: when root has
moved, this hook did not fire either, so the session that most needed the
orientation is the one that never got it. `--apply` fixes every session after it,
not the one running it.
