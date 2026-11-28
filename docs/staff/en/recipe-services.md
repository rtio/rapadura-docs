# Recipe services: setup and operation

Last updated: 2026-11-04

Two recipes need more than static pages. The **contact form** sends a visitor's message to the site owner's
inbox. **Trivia** provides a hosted room that players join from their phones. Both are **Experimental** and
off by default. This page does not claim they are Supported. Each limit below is a proposal until an operator
measures it on the machine that runs the service.

This page is for the person who runs the gateway and the person who owns the site. Agents get the same
information from the two readiness routes, `GET /v1/recipe-readiness` and `GET /v1/recipe-sites/{host}/readiness`
(`rapadura recipe readiness` reads them; see Commands below).

## Turn them on (operators)

Both switches are set in the gateway's environment (`gateway-env-*` Secret in
`rapadura-web`, documented in `deploy/gateway.env.example`). The gateway
reads them at start. If a value is not `on`/`off` or `1`/`0`, the gateway
stops and names the setting.

| Setting | Meaning |
|---|---|
| `RAPADURA_RECIPES_FORMS=on` | Contact forms. Needs the three things below, or the gateway refuses to start. |
| `RAPADURA_RECIPES_TRIVIA=on` | Trivia rooms. Needs nothing else. |
| `RAPADURA_APPS_ENV_KEY` | The sealing key (64 hex digits, `openssl rand -hex 32`). A visitor's message and the recipient's address are sealed with it. The same key and the same rotation as the apps' environment. |
| `RAPADURA_SMTP_HOST`, `_USER`, `_PASSWORD`, `_FROM` | The mail transport, the same settings the owner's notifications use. `_FROM` is the one fixed sender and defaults to `_USER`. |
| `RAPADURA_RECIPES_SMTP_TLS` | `starttls` (default) or `implicit`. There is no plaintext mode and no fallback; the server's certificate is always verified. |
| `RAPADURA_PUBLIC_URL` | Must be an `https` origin when forms are on: the confirmation link in the verification mail is built from it. |
| `RAPADURA_RECIPES_MAX_IN_FLIGHT_PER_ADDRESS` | How many recipe requests one address may have in flight at once: a whole number from 1 to 128, default 16. Anything else stops the gateway at start. See "Limits, in one place". |

No recipe setting is a command-line secret: the SMTP password is read from the environment as it is for
notifications, is never printed, logged or put in an error, and the only new flags are the two switches, the
TLS mode and the per-address cap.

When the forms switch is **off**, the service stops new forms, submissions, verification mail, and
deliveries. When the trivia switch is **off**, it stops new rooms and joins. The owner can still read or delete accepted data. Retention still applies: 30 days for messages
and seven days after a room ends. The database tables exist regardless of the switches. Recovery and cleanup
run whenever the gateway starts, so a restored copy is purged before the gateway serves requests. A gateway
that holds sealed form data refuses to start without the sealing key, even when the switch is off.

## What a site owner does

An agent can create and configure a form, but only a person can say where its messages go.

1. The agent creates the form with `rapadura recipe form create HOST --origin ORIGIN` (the route is `POST /v1/recipe-sites/{host}/forms`).
   The answer says `destination.status: "unverified"` and `accepting: false`.
2. The person opens `/apps/{host}/forms/{form_id}` in a browser, signed in with GitHub. The page shows the
   state and one box: the address that should receive the messages.
3. The person submits it. Rapadura queues a confirmation mail; a worker sends it; the link in it opens a page
   that asks for one more click (so a mail scanner that opens the link does not confirm anything). Only then
   does the form accept messages.
4. The same page lists the messages by reference and delivery state, never their text. After a message is
   *accepted by the mail provider*, the person can press "I received this". That is the person's statement and
   is kept as such; provider acceptance is not delivery.

The address never appears in an API answer, an argument, a log or the page after it is entered. Changing it
disables the form until the new address is confirmed, and messages already received stay bound to the address
that was confirmed when they arrived.

Trivia needs no human step: `POST /v1/recipe-sites/{host}/rooms` creates the room (one per site, five per
gateway), and the host console is `/recipes/host/sites/{host}/rooms/{room_id}` in the signed-in browser. The
projector is the same session's `/display` page; there is no public results or projector address.

## Permissions

Three explicit actions, never granted by default, never by `*`, always on one exact host:
`recipe.form.manage` (create, configure, delete a form), `recipe.form.read` (read, export, delete messages,
retry or cancel a delivery) and `recipe.room.manage` (create, read, command, delete a room). A person at the
browser owns their own site and needs none. The platform owner role opens none of them: the data is the site
owner's alone. To let an agent do it, the person mints a token with the action and the host:
`rapadura agent create --apps bio.example.org --actions recipe.form.manage`.

An agent can also request a change through `POST /v1/approvals` (for example, with
`action: "recipe.form.configure"`). The change can wait for the owner's approval. When it runs, it runs as the agent that
requested it. At that time, the gateway checks the token, person, grant, site, and current owner again. If
those conditions no longer permit the request, it does nothing.

## Operations

Every change is an operation: `recipe.form.configure`, `recipe.form.delete`, `recipe.submission.delete`,
`.retry` and `.cancel`, `recipe.room.create`, `recipe.room.delete`. Send an `Idempotency-Key` (or
`request_key` in the body) and a repeat answers the first operation's answer; the same key with another body is
`409 request_key_conflict`. Reading an operation needs the separate `operation.read` grant; the recipe actions
never imply it. A host's commands in a running room carry their own identity (session, request id, version) and
are not operations.

A request that waits too long returns `503` and **may have completed**. Retry with the same key before
you do anything else.

## Commands

`rapadura recipe` has three groups. Hosts are full hosts, used as typed (a short name is not completed into a
zone). `--json` prints the machine form; `--request-key KEY` is the key of every attempt of one change.

| Command | What it does |
|---|---|
| `recipe readiness ID [--site HOST]` | Maturity and this request's state, separately, with the gateway's observation of each capability. Needs `site.read`. |
| `recipe readiness ID --check-local-pdf [--pdf-helper PATH]` | Also measures `export:local-pdf` on this machine, only when you ask (see below). |
| `recipe form create HOST --origin ORIGIN [--enabled]` | Creates a form. Prints the unverified recipient, the public endpoint and the setup link. There is no recipient flag. |
| `recipe form configure HOST FORM [--origin O] [--enabled=true\|false]` | Changes the origin or switches the form on or off; what you leave out is not changed. |
| `recipe form status HOST FORM` | Metadata, delivery counts and diagnostics by reference. No message text, and no accepting state the gateway did not report. |
| `recipe form setup HOST FORM` | Prints `/apps/HOST/forms/FORM`. A person opens it signed in; there the recipient is set and, later, "I received this" is pressed. A token does neither. |
| `recipe form submissions HOST FORM [--cursor C] [--limit N]` | A page of stored messages; the human list shows references and delivery state, and prints the next cursor (also in `--json`). |
| `recipe form view HOST FORM REFERENCE` | Reads one message, content included: an explicit act. |
| `recipe form export HOST FORM --output PATH [--force]` | Writes the private export (JSON) to a 0600 file. It is written beside PATH and put in place only when the whole document arrived; a dropped connection or a disk error leaves what was at PATH. An existing file needs `--force`; a symbolic link is refused. |
| `recipe form delete HOST FORM --yes`, `delete-submission HOST FORM REFERENCE --yes` | Deletes; needs `--yes`. |
| `recipe form retry HOST FORM REFERENCE`, `cancel HOST FORM REFERENCE` | Queues another delivery attempt; cancels a pending one (the message stays). |
| `recipe room create HOST --file PATH\|-` | Creates a room from a question-set JSON file or standard input (at most 256 KiB; unknown fields are refused). |
| `recipe room status HOST ROOM [--display]`, `results HOST ROOM` | The host's private view and the scores, with whether the room has ended. Nothing is shared publicly. |
| `recipe room command HOST ROOM COMMAND --session ID --version N` | One host command (`start`, `pause`, `resume`, `advance`, `annul --question`, `remove --participant`, `end`, `restart --confirmed`). The request key is its request id. A command refused for a stale version is not refreshed and sent again; read the room and decide. |
| `recipe room delete HOST ROOM --yes` | Deletes the room and its results. |

A change prints a **receipt**: the operation id from the `Rapadura-Operation` header, state `accepted`. That is not
completion, and the command does not read the operation: `rapadura ops show ID` needs `operation.read`, which no
recipe action implies. After a timeout the change may have been made; the error prints the key, and running
the same command with `--request-key KEY` returns the first operation instead of making a second change.
`retry` says the delivery is *queued*; `provider accepted` in `status` means the mail provider took the message,
and only the person's "I received this" in the browser records that it reached the inbox.

**Local PDF check.** The gateway cannot know whether this machine can print a PDF, so a recipe that requires
`export:local-pdf` shows it as `unknown` (`client_check_required`). `--check-local-pdf` runs the helper you name
(default `testing/recipes/export/pdf.mjs` under the current directory; it is never downloaded) with Node, its pinned
Playwright, a Chromium that really launches and Poppler's tools. It replaces only that one observation, and only
when the gateway left it `unknown`: ready when a test page printed, otherwise `setup` with
`local_export_tool_missing` (the JSON `local_pdf` object says which step failed and what versions were measured).
The state is recomputed by the same evaluator; a refusal from the gateway, any other observation and the
recipe's Experimental maturity are not changed. Without the flag nothing runs.

## Keys, backups and restores

* The sealed values (messages, addresses, confirmation tokens) are resealed by `rapadurad admin env-reseal`
  with everything else, and are in `rapadurad admin env-keys inventory`.
* The deletion of a message leaves a content-free keyed tombstone for 30 days so a replay is refused rather
  than accepted again. The abuse counters and the digest of a verified recipient are keyed the same way. These
  **cannot be sealed again**. A key that made one stays until the tags it made have expired: `env-keys
  retire` counts the live ones per key and refuses, naming them, and allows once they are gone. It is not a
  timer since the rotation.
* The backup manifest lists those keys too, so a retained backup keeps its keys. Restoring a copy runs the
  cleanup before serving: a message older than 30 days is gone when the gateway answers its first request.
* Trivia question sets carry answer keys and stay private rows in the gateway's SQLite file. They are not
  encrypted by the application: treat the file and its backups as private.
* Deleting a site cancels its unsent mail and deletes its rooms and their guest tokens at once. Restoring the
  site brings neither back. Purging a site removes every row that names it.

## Limits, in one place

The following limits are proposals:

- Each gateway process permits 128 concurrent recipe requests, with a 10-second deadline per request.
- One address may hold 16 of those 128 at once (`RAPADURA_RECIPES_MAX_IN_FLIGHT_PER_ADDRESS`). The next request
  from that address is refused with `429 capacity_exhausted` and `Retry-After: 1`; other addresses are served.
  The cap keeps one address from holding every place. A venue whose guests share one address needs more: at 16,
  five trivia rooms of fifty guests, each room behind one address and polling every two seconds, had 343 of
  about 69,000 requests refused and retried (measured 2026-11-27 on the devbox). Raise it to 64 for such an
  event. Every place given to one address is one fewer address a slow client needs to hold them all.
- Two mail sends can run at a time, with 15 seconds for each send.
- A client can send ten accepted messages per ten minutes; a site can receive 200 per day.
- A room permits 50 players, and the gateway permits five active rooms.

A private export allows 10 seconds between successful body writes and up to 60 seconds for each blocked socket
write or flush. Empty writes or flushes do not renew the idle window. The export holds one request slot until
it finishes. An export that makes progress can take longer than 10 seconds. A stalled connection fails visibly
as a broken download; it does not produce a shorter document that parses.
