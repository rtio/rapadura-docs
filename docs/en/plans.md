# Plans

A **plan** describes the exact change a request or operation makes and the
state it was made against. Before a change, ask for a plan with `rapadura
plan` or the `plan_change` tool. The plan describes what would happen,
whether the change needs a person's approval and why, its conditions, and
what cannot be undone. Asking for a plan stores, starts, and changes nothing.

This page is written for the person who decides a request, the person who
owns an app, and an agent that plans before it acts. The operations page
(operations.md) says how a change is accepted, queued and finished; the
two meet where an approved request becomes an operation.

## Plan a change

```sh
rapadura plan agenda --action site.rollback --version 3
rapadura plan agenda --action env.apply --set APP_URL=https://x.example --secret MAIL_PASSWORD --unset DEBUG
rapadura plan agenda --action cron.set --jobs-file jobs.json
rapadura plan blog --action domain.add --domain www.example.com.br
```

Over HTTP it is `POST /v1/sites/{host}/plans`; for an agent it is the tool
`plan_change`. The body names the action and what it changes:

| action | what to send |
|---|---|
| `site.publish` | `version` of an upload that is held for a decision; without it the plan describes the conditions and says the artifact is named once the archive is uploaded |
| `site.rollback` | `version`: the one to roll back to |
| `site.delete`, `site.restore`, `site.purge` | nothing else (purge is the owner's) |
| `env.apply` | `env.set`: `[{key, kind, value}]` (a value only for a variable), `env.unset`: `[{key}]` |
| `cron.set` | `jobs`: the whole new list |
| `caps.set` | `caps` (the owner's) |
| `domain.add`, `domain.remove` | `domain` |

The answer:

| field | meaning |
|---|---|
| `plan` | the canonical plan (sorted keys, no spaces) |
| `digest` | its SHA-256: what an approval of this plan binds |
| `requires_approval`, `why` | whether the change waits for a person, and the rule that says so |
| `conditions` | what the plan holds under: the live version, the environment revision, the names of the secrets, the jobs, `agent_code` |
| `recovery` | what cannot be undone (below) |

A plan runs the same checks as the change: the agent's grant, the kill
switch, input validation, and rollback policy. If the change would be
refused, the plan returns the same error. A plan never reads, stores, or
echoes a secret's value. Only its name counts. An agent cannot plan a
secret; that is a person's action.

## What a plan holds

```
artifact      the version, the digest of the upload, and for an app the digest
              of the image its build made
env_revision  the newest revision of the environment
secret_refs   the secrets the code runs with: names and a keyed tag that
              changes when a value does (never a value or a fingerprint;
              the tag cannot be tested without the gateway's key)
cron, caps    the jobs and the caps
changes       what the change sets and removes: a variable by key and value,
              a secret by name, a domain
preconditions the live version, the environment revision, a hash of the jobs,
              agent_code, whether the site is deleted
actor         the token and the person the plan is made for
```

## An approval is bound to its plan

When a request has to wait (an agent's publish, a new cron command or a
change to the environment on an app with a secret; a custom domain; a
member's change to the community site's environment), the gateway builds
its plan, **binds the plan's digest to the request** and accepts the request
as an operation in `awaiting_approval`. The approvals page, `/me` and
`rapadura approvals` show what the request is bound to: the artifact (the
version, the digest of the upload, the digest of the image), the
environment revision, the names of the secrets, the jobs, the caps, what the
plan holds under, and the digest. Never a secret's value.

When the person approves, the operation is queued. When the request runs,
the operation claims the app so only one change runs at a time. The gateway
checks the requester's token and grant again. It also **builds the plan
again from the current state**. If the digest differs from the approved one,
nothing runs. The request ends `executed`, with the error `stale_approval`
(409), and the operation ends `failed`. The failure is final: request a new
plan and approval.

So an approval goes stale when, after the request was filed, the live
version changed, a variable or a secret was set or removed (the
environment moved to a new revision), the jobs changed, `agent_code` was
switched, or the app was deleted. Domain requests ignore which version is
live: a static site publishes while a request waits days for the owner.
Typical effects:

- Several held changes to one app's environment are approved in order; the
  first moves the environment, so the others are stale. Ask for them again
  (asking again for the same change while the first still waits replaces
  it: the old request is closed as superseded and a new one holds a plan
  against the environment as it is), or send one batch.
- A person's own change between the agent's request and the owner's yes
  makes the request stale. That is the point: the owner approved a state
  that is no longer the state.
- A held publish goes stale when another version went live meanwhile; the
  held version is closed like a denied one (its source is removed).

The check and the write are one step: an environment change holds the
app's environment lock from the check to the write, and a promotion checks
the plan again under that lock right before the version goes live, so no
other change lands in between. (A version held before images were recorded
is built when approved, and its build reads the variables then; it has
only the check before the build.)

A request filed before plans were bound has no digest. It runs with the
executor's own checks, as before. The log records this.

The request's operation follows the decision: a no, or the 7 days, cancels
it (`cancelled`); a yes queues it; if the app is busy, or the executor
could not apply it this time, it goes back to `queued` with the request
and the gateway tries again; the executor's end is `succeeded` or `failed`.
A revoked requester ends it `cancelled` with the reason `grant_revoked`.
An operation cancelled before the yes closes the request instead of
running it.

## Promotion runs the image that was built

An app's build runs at upload, in isolation, with the variables only. The
version records the digest of the image it made, and the plan names that
digest. Approving a held version **starts that image**: nothing is built
again, and the result says so. If the tenants VM no longer has the image,
the approval is stale (`stale_approval`, "a new plan builds it again"): the
version is closed, and nothing is built or started silently. A version held
before images were recorded has no digest and is built when it is
approved, as before.

The VM checks it too. Every start of a version (a publish, an approval, a
rollback, the redeploy of a change to the environment) carries the digest
that was recorded, and the tenants VM reads the id of the image it is about
to run and refuses when it is another: an image replaced or rebuilt there
out of band. Nothing is started. For an approved request that ends as
`stale_approval` (the executable is not the one that was approved); for any
other change it fails, with a message that the image is not the one that was
built, and the live version keeps serving. A gateway talking to an agentd
from before this check (one that does not announce it, see
[the agentd protocol](admin.md#the-agentd-protocol-and-the-order-of-upgrades))
refuses the start, nothing started (it cannot check the image, and the digest
cannot be sent: that agentd's strict decoder would refuse the field). Only
`RAPADURA_ALLOW_UNPINNED_START=1`, a transition setting, lets it start
unpinned, and then the receipt, the result and the operation's progress say
`NOT PINNED` in words and `rapadura_unpinned_starts_total` counts it. Upgrade
agentd before the gateway.

## What a rollback does not undo

Every receipt and plan carries the limits of undoing the change:

```
code      rollback to a retained version is possible with rapadura rollback
data      a database migration the code ran is not reversed by a rollback
external  messages sent and changes made outside the app are not reversed
```

A code rollback restores the previous version's code. It does not reverse a
migration run by the newer code; the next start runs migrations again. It
also does not reverse external actions such as mail, payments, or calls to
other services. A container whose migration fails does not start; the
previous version keeps serving. The migration's completed changes remain.
See [Apps](apps.md#what-a-rollback-does-not-undo).

## Review states and named exceptions

Every version has a `review_state`:

| state | meaning |
|---|---|
| `reviewed` | a person is recorded: the publisher of a person's version, the person who approved an agent's, the person who ran `rapadura app review` |
| `unreviewed` | an agent made it and nobody reviewed it |
| `unknown` | no one is recorded and no agent made it: a version from before anyone recorded who reviewed it |

The migration does not invent a review: a database carried over from
before reviews were recorded leaves its old versions and jobs `unknown`. The
code gate treats `unknown` like `unreviewed`: a person's first secret on
the app waits for a review (`app_code_unreviewed`), and an agent does not
roll back to it.

The owner can let an app keep running its unreviewed and unknown code with
its secrets under a **named exception**: a kind, a note, the owner who made
it and a deadline (at most a year).

```sh
rapadura admin exception add agenda.rapadura.net --kind review_backfill --expires 90d --note "carried over from 0.15, read on 2026-10-28"
rapadura admin exception list [--all]
rapadura admin exception close 3
```

While it is open, `show_site` shows `exception: {kind, owner, expires_at}` and the
approvals page says "runs under a named exception until <date>"; it is
never shown as a review, the version stays `unknown`, and an agent's new
code still waits for the person. When it expires it stops counting at once
and the sweep closes it. Only the owner, as a person, makes, lists and
closes exceptions. See [Administration](admin.md#migration-exceptions).
