# Operations and request keys

Every change to a site, an app, or the community site is an **operation**.
The gateway creates a record before it starts the change. The record has an
ID, a state, and a result.
This page explains how a person, script, or agent can send a change, retry
it safely, and check whether it finished.

## An operation

A receipt includes the operation that made it. Receipts cover publishes,
rollbacks, deletes, restores, cap and job changes, and artisan runs. The HTTP
response to any change includes the ID in the `Rapadura-Operation` header:

```json
{
  "operation": {
    "id": "op_01JB3Q8Z0M6W0V1K7T4N2R9XYA",
    "action": "site.publish",
    "state": "succeeded",
    "reason": "ok",
    "reason_text": "version 4 is live",
    "next_actions": ["read the result; the change is live only if the result says so"],
    "recovery": {"code": "...", "data": "...", "external": "..."}
  }
}
```

For `queued` or `running`, wait with `rapadura ops wait <id>` or check
`get_operation` in MCP. Even when the operation has `succeeded`, check its
reason and receipt before reporting that a version is live.

| state | meaning |
|---|---|
| `awaiting_approval` | waits for a person's decision; holds nothing |
| `queued` | accepted, not started |
| `running` | started; it holds its site, one change at a time |
| `succeeded` | done; the result is the receipt |
| `failed` | ended with an error; `reason` and `reason_text` say why and what was kept |
| `cancelled` | stopped on request (or because the token that asked lost its right); the text says what stopped and what remains |
| `needs_attention` | the gateway cannot tell how far it got (it stopped while the change ran and the inspection was not conclusive); the owner looks, then resolves it. A cancel does not close it |

`reason` is a stable code: `ok`, `refused`, `build_failed`,
`activation_failed`, `health_failed`, `grant_revoked`, `cancelled`,
`gateway_restarted`, `stale_attempt`, `uncertain_result`, `conflict`,
`quota`, `timeout`, `degraded`, `held`.

For a publish, `succeeded` with reason `held` means the build finished
without making the version live. A held job list also waits for a person's
decision. The result names the request.

The actions are `site.create`, `site.publish`, `site.rollback`,
`site.delete`, `site.restore`, `site.purge`, `cron.set`, `caps.set`,
`domain.remove` and `artisan.run` (and, from the same kernel, `env.apply`,
`domain.add` and `laravel.env`).

`progress` lists the safe points the change passed (`received`, `build`,
`run`, `switch`, `block`, `stage`, `activate`, ...), each with a time and
what it found. `recovery` states what undoing means (see "What a rollback
does not undo" below).

### Following a change

In [Operations](https://agents.rapadura.net/me/operations), select the action
name to see details and progress. **Operation state** matches the exact
state. A held build and the request to promote it have separate operations.

If a link has an invalid or repeated filter, correct the marked field.
Enter a single **Full hostname**, such as `meetup.rapadura.space`, or
choose one **Operation state** from the list. The other valid filter stays
in place. Select **Filter operations** to load results or **Clear filters**
to remove both filters.

- `succeeded` includes **Built, waiting for approval**. The build finished
  with reason `held`. Its receipt records what happened at build time.
- `awaiting_approval` finds operations that need approval before they run
  (**Waiting for approval**).

For current decisions, follow the request number from the operation.
For example, **Review request #12** opens
[Requests](https://agents.rapadura.net/me/requests) at `/me/requests?request=12`.
For **Waiting for owner approval**, **Track request #12** opens the same
page to check the status. Without a number, **Open Requests** shows the
list. Only the Rapadura owner can decide an owner request, using
**Review owner request #12** or **Open owner review** to open
[Approvals](https://agents.rapadura.net/approvals).

If the page fails to load, select **Reload this page** to return to the
current valid request number or filtered operations list. Check the
result against the receipt before resubmitting a change or decision.

**Requests** checks what your account can see and brings the matching
number into view. If you can act on it, **Linked request** marks the
decision. Otherwise it marks the matching entry in **My requests**.
Opening the link never selects or submits a decision. If the check fails,
decisions stay disabled. Select **Check current requests** and verify the
result of any previous submission before retrying. For a missing or invalid
number, see [Follow a request](../../en/troubleshooting.md#follow-a-request).

To check who acted, open [Activity](https://agents.rapadura.net/me/activity).
Under **Actions by you and your agents**, **Actor type** records a person or
an agent. **Via** records the channel. Either field can say **Not recorded**
independently. A browser sign-in can show `web` under **Via** with no
recorded actor type.

The owner examples below use the devbox name, `rapadurad admin`.
In the gateway pod, use `rapadura admin`. The CLI members download
has no `admin` command. For a held domain migration, the owner must
correct the cause and use `admin domains retry` with the operation ID.
The gateway refuses `admin ops resolve` for a domain migration.

```sh
rapadura ops show op_01JB…        # state, reason, steps, what to do next
rapadura ops list --host meetup.rapadura.space --state running
rapadura ops wait op_01JB… --timeout 10m
rapadura ops cancel op_01JB…
rapadurad admin ops resolve op_01JB… --outcome succeeded --note "the app is up in the apps lane"
```

`ops wait` polls until the operation is final and exits **0** when it
succeeded, **1** when it failed or was cancelled, **2** when it needs
attention and **3** when the timeout ran out first. The HTTP routes are
`GET /v1/operations/{id}`, `GET /v1/operations?host=&state=`,
`POST /v1/operations/{id}/cancel` and `POST /v1/operations/{id}/resolve`
(`{"outcome": "succeeded|failed|retry", "note": "..."}`, the owner's, a
person's; `retry` only for an approved request, see [Reference](#reference)). MCP has `get_operation`, `list_operations` and
`cancel_operation`; resolving is never an agent's.

You can read your own operations and those of your sites. The owner can read
all operations. An agent can read operations for apps named in its grant
(the `operation.read` action).

A request that waits for a decision is an operation too, and every client
shows it next to the request: `rapadura approvals` prints `operation: <id>
(<state>)` with what the state asks of a person, the lists (`GET
/v1/approvals`, the approvals tools) carry `operation_state` and
`operation_next`, and the web pages show the same on `/approvals` (the owner's
requests and recent decisions) and `/me/requests` ("Code from your agents" and "My
requests"): a request that waits reads `awaiting_approval`, an approved one
`queued`, `running`, then `succeeded` or `failed`, one that needs a person
`needs_attention` with how the owner resolves it.

### Cancelling

A `queued` operation is cancelled at once. A `running` one is asked to stop
and reads the request at its next **safe point**: before the build, before
the container is started, before the switch, before the block of the site is
rewritten. It stops there, ends `cancelled`, and says what stopped and what
remains. **A cancel never undoes what already ran**: a build that finished
leaves its image until the next switch prunes it, a container that started is
removed only because it never served. A version that never went live is
marked `failed`. The person whose change it is, or the owner, cancels; an
agent cancels only its own.

An operation that is `needs_attention` is **not** cancelled: it is the owner's
to resolve, after a look at the app (`rapadurad admin ops resolve`, below), so
that nobody ends it and quiets its alert without looking. Only the owner,
acting as a person (not through an agent or the connector), closes it with a
cancel. A cancel from the person or the agent whose change it is gets `409`,
saying that the owner resolves it, and the operation stays as it was.

### When a token is revoked

Revoking a token cancels its queued operations at once. It asks running
operations to stop at their next safe point. Both end `cancelled` with reason
`grant_revoked`. Revocation does not undo work that already ran. Revocation
includes `rapadura agent revoke`, logout, OAuth revocation, and reuse of a
rotated refresh token. Refresh-token reuse revokes the whole connection.

### When the gateway stops and restarts

A stop (SIGTERM, which every restart and successor rollout sends) drains first:
the gateway stops accepting new requests (a request that arrives meanwhile is
refused at the connection, as for any restart), lets the requests and the
changes in flight finish, and exits; the bound is `--drain-timeout` (120 s by
default, `RAPADURA_DRAIN_TIMEOUT`), below the Pod's termination grace period.
A change still running at the bound is cut and left to the recovery below, as
a crash leaves it.

Before it serves, the gateway looks at every operation that was running,
against the actual state (the store, the files on disk, what the apps lane
reports), and ends it: `succeeded` when the state is the change's, `failed`
when nothing of it reached the state, `needs_attention` when the evidence
disagrees or cannot be read. It never runs a change again to find out. For a rollback, a delete or a restore it
reads the block on disk and the link (a static site) or the apps lane (an
app) and weighs them against the store: if the change was applied there but
the store was behind, the store is corrected and the operation is `succeeded`
(with the receipt a retry gets); if neither shows it, `failed`; if they
disagree in a way it cannot settle, `needs_attention`, with both facts in the
note. The
reason is `gateway_restarted` and `progress` ends with a `recovery` step
saying what it found. A version left `uploading` by the stop is resolved
with its operation. `queued` operations stay queued; operations awaiting an
approval are not touched.

An environment change (`env.apply`, `laravel.env`) is inspected the same way.
For an app, the record decides when it can (the revision's text and the
pointers); when the apply never finished, the apps lane says: the serving
container started with the revision's file means `succeeded` (and the store
is brought in line as a verified apply would), the file and container of the
revision applied before mean `failed` (nothing changed), anything else is
`needs_attention` with both facts. For the community site the revision's text
decides; an apply that never recorded how it ended may have written the block
or not, so a person looks at `.env`. A failed result is kept: sending the
request key again answers the operation (`gateway_restarted` and the other
reasons, 409), not a gateway error. An approved request whose run never
started (a stop between the yes and the run) is told so ("the gateway stopped
before running it; approve it again to run it"), so it expires at its
deadline with its operation instead of waiting for ever.

An approved request keeps what its operation ends with: when recovery finds
the change in place the request is `executed` with that, at once (and the
owner's resolve does the same), never later "expired, not applied". An
approved agent change (`app.code`: a held version, a job list) whose run was
cut and whose inspection says nothing of it happened is run again: its
operation is queued again, the request gets a `waiting:` result, and the
sweep retries it once a minute until it applies or its deadline passes (the
retry takes a fresh sequence and checks its plan again, so nothing runs
twice). When the inspection cannot tell (every approved environment change),
the operation is `needs_attention`, the request says so, and nothing runs it
or drops it until the owner resolves the operation (`retry` runs it again).
A request of another kind (a domain, a Laravel environment change) approved
while its app is busy answers 409 `request #n waits: ...; approve it again once
the app is free`: the gateway does not retry those, the reason is stored as the
request's result so the deadline applies, and a new yes runs it.
An inspector says "failed" (and an approved request is run again) only when it
read the apps lane and saw the change did not happen; a lane that did not
answer is `needs_attention`, because the lane is written before the store.
Resolving as `succeeded` the operation of an approved publish whose switch
happened and was not recorded first checks that the lane serves the version
(the resolve is refused, with the reason, when it does not or cannot be
read), then records it live and current, with an audit row, and brings web's
block to it if the stop came before the block was written.
A held version whose request was never filed (the stop came between the two)
is ended `failed` with a note to publish again, never left "held" with
nothing to decide it.

### When the apps lane does not answer

If agentd does not answer the run or the switch of an app (a timeout, a
connection reset), the change may or may not have happened, so the gateway
asks the lane's status before it decides. The new container serving: the change
goes on (the receipt warns that the answer was lost). The previous version
serving: it failed, as when the lane refuses. The status unreadable too, or
serving neither: the operation ends `needs_attention` with reason
`uncertain_result`, nothing is stopped or reverted, the store is not changed,
and the owner looks at the app and resolves it.

An environment change whose restart is uncertain this way ends the same: the
file is stored and in the lane, nothing is sent back, `env_state` is degraded so
that no other change follows blindly, and the answer is `uncertain_result`
(502), not a failure. The community site's `.env` is the same when the
applier does not confirm the write and putting the old block back does not
complete.

Known limit: resolving such an operation as `succeeded` or `failed` records
the owner's word and changes nothing else. If the lane turned out to serve the
new version, the store keeps naming the old one (and the new version stays
`uploading`) until the next publish or rollback of the app puts the two back
in line.

### The newer change wins

When the gateway accepts a change, it assigns the next number for that site.
Each request to the apps lane carries that number. If the lane has since
applied a higher number, it refuses the request. This can happen after a late
retry or a request from another gateway. The operation ends `failed` with
reason `stale_attempt`: "a newer change was applied". Nothing is undone;
the newer change continues to serve.

## Request keys

A **request key** makes sending a change again safe. Send the same change
with the same key and you get the first attempt's operation back, not a
second change. This is what a client does when its connection dropped before
the answer arrived, and what an agent does when it is unsure a tool call
went through.

- **Where to put it.** HTTP: the `Idempotency-Key` header. MCP: the
  `request_key` argument of every write tool. CLI: every command sends a
  fresh random key and reuses it when it retries; `--request-key KEY` lets
  you pass your own (to retry a command from another shell). A JSON body
  takes the field `request_key`, an upload the form field `request_key`
  before the archive; with the header too they must be the same key (else
  `400`).
- **What it may be.** 1 to 128 printable ASCII characters, anything you can
  repeat, except a key that starts with `approval-`: the gateway keeps that
  prefix for the operations of approval requests (`400 invalid_request`). A key belongs to the person: yours never meets anyone else's.
- **What "the same change" means.** The gateway hashes (SHA-256) the action,
  the target and the payload as canonical JSON (sorted keys, no spaces), and
  for a publish the SHA-256 of the archive and the message. The same key with
  the same hash returns the existing operation (`200`/`201` with the stored
  receipt once it finished, `409 operation_not_final` with the operation in
  the body while it still runs). The same key with another hash is `409
  request_key_conflict`, naming the operation, and nothing is changed. The
  other operation (its id, action and host) is named only to someone who may
  read it, as for `GET /v1/operations/{id}`: an agent whose grant does not
  cover that app is told the key was used for another change, with no
  `operation_id`. An artisan run's hash holds its arguments with every
  `--secret` value hidden, and a keyed tag (an HMAC under the gateway's key)
  of the hidden values, so the hash kept in the database cannot be used to
  test a guess of the value; the same arguments still match, another secret
  is a conflict.
- **A publish that creates its site first** is two changes: the create goes
  under the key plus `#create`, the publish under the key.
- **No key.** The gateway makes one (`auto:` and the operation id) and a
  retry would be a second change; the receipt's warnings say "no request key:
  a retry would make a second change". A gateway run with
  `RAPADURA_REQUIRE_REQUEST_KEY=1` refuses a change without a key with `400
  request_key_required`. That is the pilot's setting; send a key always and it
  makes no difference to you.
- **How long.** A key is remembered while its operation is active and for
  **7 days after it finished** (`expires_at` on the operation). After that
  the same key is a new change: the gateway deletes the operations past their
  retention at start and once an hour while it runs, so this holds without a
  restart.
- **Failures are remembered too.** A change that failed answers the same error
  on a retry with its key; to try again after fixing the cause, use a new key.
  An artisan run's stored result has any `--secret=` value masked, so a replay
  shows `[redacted]` where the first answer showed the value.

Two changes to one site cannot run at once: the second is `409
operation_conflict` naming the one that runs. **An environment change is the
exception: it holds no operation slot** (`env.apply`, `laravel.env`), whether
a person made it or a yes approved it. What keeps it apart from the other
changes is the app's environment lock, which every change of the environment
takes, and the jobs, a delete, a restore and a purge take too: the second of
two waits for the first and then runs; it is not refused. A publish or a
rollback beside an environment change is not refused either: a change made
while a publish runs rides on the version that goes live, and one that meets
the switch waits for it (see "During a publish" in [Apps](apps.md)). An
environment change that waited for a delete is refused `404` ("was deleted"),
as a publish is. A publish is accepted once its
archive has arrived (the key binds the archive), so two uploads may be on
their way together; the second to be accepted is the one refused. A delete of
the site that finishes while a publish is still uploading ends that publish
`404` ("was deleted") when it is accepted: it never puts a deleted site live.

A client that goes away does not leave a change running: whatever the gateway
accepted ends in a state it records, and the client finds it with the key it
sent. A request filed by a client that goes away is filed whole (its plan, its
operation) or not at all, and an owner's yes, once recorded, is carried out
whether or not the tab, the CLI or the connection that said it stays.

### Limits

A person has at most `RAPADURA_MAX_PENDING_PER_USER` changes queued or
running (default 2). An agent also has its own cap, `limits.max_pending` of its
grant (`rapadura agent create --max-pending`), or the gateway's default when
the grant names none; past it a change is `429 capacity_exhausted` with
`Retry-After`. `rapadura limits` shows the places held, named by operation:
the holder of a reservation is `op:<id>`.

## An agent's publish on an app with secrets

For an app with a secret, an agent's publish is built before it waits for
approval. The isolated build receives the app's variables and no secrets.
The version records the image digest (`image_digest`), so the person approves
the built image. The publish operation ends `succeeded` with reason `held`
and the text "NOT live: ... built and held". The version is not live; the
receipt's `pending` names the request.

The source is kept. If the recorded image is missing, the approval becomes
stale. Request a new plan/publish instead of rebuilding under the old approval.
When approved, the recorded image starts without a rebuild. A denied version keeps no source. Its image stays
in the apps lane until the next switch prunes it; the keep list excludes
it and the image never runs.

## What a rollback does not undo

Every receipt states it (`recovery`): a rollback puts the previous version of
the **code** back. A database migration the code ran is not reversed, and
messages sent or changes made outside the app are not. A rollback to a
version whose image the lane pruned builds it again from the kept source and
says so in the receipt's warnings.

## Reference

Every value an operation, a refusal or a retry can carry, with where the code
sets it. The request and answer bodies are in [API examples](/docs/en/api-examples.html);
every error code has a row in [Error codes](/docs/errors.html). Sources are files
under `internal/`; "set in" names the function that writes the value.

`timeout` is defined in `api/types.go` and no code sets it in this version:
nothing in the reference below produces it. `uncertain_result` is set, by the
switch and the environment paths named in its row.

### Operation states

| state | meaning | what a client does next | set in |
|---|---|---|---|
| `awaiting_approval` | filed; waits for a person's decision; holds no site | wait for the decision (the approvals page, `rapadura approvals`); cancelling it is also possible | `api/types.go` (`OpAwaitingApproval`); filed by `gateway/core_release.go` |
| `queued` | accepted and approved, not started; a cancel ends it at once | poll `GET /v1/operations/{id}` until it is final; do not tell anyone it is done. Only an approved request is queued; a direct change runs at once | `gateway/core_release.go` (approval), `core_approvals.go` (`runApproval`), `core_ops.go` (`ResolveOperation` with `retry`, approved requests only) |
| `running` | started; it holds its site (one change at a time) | poll until final; a cancel asks it to stop at its next safe point | `core_ops.go` (`accept`, default state); `store/operations.go` (`ClaimOperation`) |
| `succeeded` | done; the result is the receipt. With reason `held` it is **not live** | read the result; the change is live only if the result says so | `core_ops_run.go` (`finishWith`, `successReason`); `core_approvals.go`; `core_env_apply.go` |
| `failed` | ended with an error; `reason` and `reason_text` say why and what was kept | read the reason; send the change again with a **new** key once the cause is fixed. The same key only replays this failure | `core_ops_run.go` (`finishFailure`); `core_ops.go` (`ResolveOperation` with `failed`) |
| `cancelled` | stopped on request, or because the token that asked lost its right; nothing that ran was undone | read what stopped and what remains; a **new** key if the change is still wanted | `store/operations.go` (`CancelOperation`); `core_ops.go` (`stopTokenOperations`); `core_approvals.go` (`runApproval`); `core_ops_run.go` (`finishFailure`) |
| `needs_attention` | the gateway cannot tell how far the change got; it will not change by itself | a person inspects the app and the operation's progress; the owner resolves it with `rapadurad admin ops resolve <id>` (or `POST /v1/operations/{id}/resolve`): `succeeded`, `failed`, or `retry` for an approved request only. For a direct change, `failed` and then a **new** key. A cancel from anyone but the owner as a person is refused (`409`) | `core_ops.go` (`RecoverOperations`, `finishErr` for `uncertain_result`); `core_ops_inspect.go` (`found`) |

A state is final when it is `succeeded`, `failed` or `cancelled`
(`api.OperationFinal`). `needs_attention` is not final.

### Reason codes

`reason` is set on an operation when it ends, or when it changes state for a
stated cause. "Next step" says whether a retry uses the **same** request key
(the same change again), a **new** key (a new attempt), or a **person**.

| reason | meaning | set in | next step |
|---|---|---|---|
| `ok` | the change did what was asked | `core_ops_run.go` (`successReason`); `core_approvals.go`; `core_env_apply.go` | none: read the result |
| `refused` | a check said no before anything ran | `core_ops.go` (`reasonOfError`: the codes `forbidden`, `grant_denied`, `unauthorized`, `invalid_request`, `not_found`, the archive and slug codes; any other error below 500) | a person when the cause is a grant or a permission; otherwise fix the request and send it with a **new** key |
| `build_failed` | the build step failed | `core_apps.go` (`buildImage`, `rollbackApp`) | fix the source or the build; **new** key |
| `activation_failed` | nginx, the apps lane's switch or web's block refused; the previous version still serves. Also set when the gateway itself failed while the change ran (its text says "a bug; the state is unknown") | `core_ops.go` (`reasonOfError`, status 500 and up); `core_ops_run.go` (`finishWith`); `core_env_apply.go` (`applyEnv`, `takeBack`); `core_laravel_env.go` | after the cause is fixed, **new** key; for the "state is unknown" text, a person looks first |
| `health_failed` | the new version did not answer its health check; the previous version serves | `core_env_apply.go` (`applyEnv`); `core_laravel_env.go` (`laravelRevert`) | **new** key once the app answers; a person reads its logs first |
| `grant_revoked` | the actor's token or grant no longer covers the change when it was about to start | `core_ops.go` (`stopTokenOperations`, the claim of an approved request); `core_approvals.go` (`runApproval`); `core_ops_run.go` (`finishFailure`) | a **person** mints a new token or grant (`rapadura agent create`); the same token cannot succeed |
| `cancelled` | stopped at a safe point, or cancelled while queued | `core_env_apply.go` (`cancelledEnv`); `store/operations.go` (`CancelOperation`); `core_ops_run.go` (`finishFailure`) | **new** key if the change is still wanted |
| `gateway_restarted` | the gateway stopped while the change ran; the actual state was inspected and the operation ended by what it found | `core_ops.go` (`RecoverOperations`, `ResolveOperation`); `core_ops_inspect.go` (`found`); `core_ops_run.go` (`recoveredFailure`) | `needs_attention`: the owner resolves it. `failed`: **new** key |
| `stale_attempt` | the apps lane applied a newer change to the site since this one was accepted; this one changed nothing | `core_ops.go` (`reasonOfError`); `core_ops_run.go` (`staleError`); `core_env_apply.go` (`applyEnv`) | **no retry**: the newer change serves. A change that is still wanted needs a new plan and a **new** key |
| `uncertain_result` | the apps lane did not answer a run or a switch, or an environment change's restart or `.env` write is unconfirmed, and the status could not settle it. Nothing was reverted; the store was not changed | `core_ops.go` (`finishErr`: an error with code `uncertain_result` ends `needs_attention`); `core_apps.go` (`uncertainSwitch`, from `appGoLiveNote`); `core_env_apply.go` (`uncertainEnv`); `core_laravel_env.go` (`uncertainLaravelWrite`) | do not send it again yet: read the app, then a **person** (the owner) resolves the operation. A retry with the same key answers `operation_not_final` until then |
| `conflict` | another change to the site was running | `core_ops.go` (`reasonOfError`: `publish_in_progress`, `operation_conflict`); `core_approvals.go` (`reasonOfWait`) | wait for the other change (`rapadura ops wait <id>`), then send again with a **new** key if this operation was kept as failed |
| `quota` | a limit or a reservation refused it | `core_ops.go` (`reasonOfError`: `quota_exceeded`, `storage_quota_exceeded`, `disk_space_low`, `capacity_exhausted`) | wait `retry_after` (see Retrying), or a **person** raises the limit; then a **new** key, since the failure replays |
| `timeout` | the work passed its deadline | **not set by any code in this version** (`api/types.go` only) | not applicable in this version |
| `degraded` | a compensating rollback did not complete; the state is explicit, not restored | `core_env_apply.go` (`takeBack`); `core_laravel_env.go` (`laravelRevert`); `core_ops.go` (`reasonOfError`: `env_degraded`) | a **person** must look; no further change to that environment is taken until a revision that passes is applied (`rapadura app env apply`) |
| `held` | the work is done and waits for a person: a version built and held for approval is `succeeded`, but **NOT live** | `core_ops_run.go` (`successReason`); `core_ops.go` (`operationView` next actions) | none for the client: a **person** decides (the approvals page or `/me`); the same key returns the receipt |

### Replay: what a retry with a key gets

A key that was recorded answers the retry with what the first attempt got
(`core_ops_run.go`, `replay`): a succeeded operation returns its stored
receipt; a final one returns the error it ended with; an operation still going
(or waiting for a decision, or `needs_attention`) answers `409
operation_not_final` and starts nothing. A final operation with no stored error
(a cancel while queued, a recovery, a resolve by hand) answers the error its
reason matches (`operationError`: the code of the reason, for example
`operation_cancelled` or `gateway_restarted`, with the operation id; status
409, or the status the reason implies). Such an operation never answers
`internal`.

**Which answers record the key.** A key is recorded only when the change was
accepted: the operation row exists under the key and the answer names it (the
`Rapadura-Operation` header, and `operation` in a body). A refusal before
acceptance, and a refusal inside the acceptance transaction, record nothing:
the transaction is rolled back (`store/operations.go`, `AcceptOperation`).

| answer | where it is refused | key recorded? | the same key again | next try |
|---|---|---|---|---|
| `request_key_required` (400) | before acceptance (`core_ops.go`, `accept`) | no | refused until a key is sent | send a key |
| `invalid_request` for a malformed key (400) | before acceptance (`accept`) | no | refused until the key is fixed | fix the key |
| `grant_denied` (403) | `authorize`, before acceptance (`core.go`, `Publish` calls it first) | no | refused until the grant covers it | a **person** grants it, then send the change |
| `archive_too_large` (413) and other refusals of the upload before the change exists | before `admit` and acceptance (`core.go`, `Publish`) | no | the upload is taken again | fix the archive or the request |
| `disk_space_low` (503) before the upload, or when the received archive would not fit | `checkSpace`, before acceptance (`core.go`, `Publish`, both measurements before `begin`) | no | starts the change once there is room | the same key once the disk has room |
| `capacity_exhausted` (429) from admission: the person's pending changes, uploads or worker slots | `admit`, before the upload and acceptance (`core.go`, `Publish`; `core_quota.go`; an environment change takes its places before it accepts the operation, `core_env_apply.go`, `commitEnv`) | no | starts the change once there is room | the same key after `retry_after` |
| `capacity_exhausted` (429) from the agent's own cap | acceptance transaction (`store.ErrTooManyActive`, rolled back) | no | starts the change once there is room | the same key after `retry_after` |
| `operation_conflict` (409) | acceptance transaction (`store.ErrOperationConflict`, rolled back). `operation_id` names the **other** change that holds the site; there is no `Rapadura-Operation` header | no | starts the change once the named operation has ended | the same key after the named operation ends |
| `request_key_conflict` (409) | acceptance: the key already belongs to another change (`store.ErrRequestKeyConflict`). `operation_id` and the `Rapadura-Operation` header name **that** other change, to a caller who may read it (else the message alone) | the key stays on the other change; this request is not recorded | the same 409 for the same request | a **new** key for a new change |
| `operation_not_final` (409) | replay of an operation still going, waiting, or `needs_attention` (`replay`) | yes (it is that operation) | the same 409 until it is final or resolved | do not send a new key; wait for it, or a person resolves it |
| a failure after acceptance: `archive_forbidden_file`, `archive_invalid`, `disk_space_low` (the lane's own measurement while it stages), `storage_quota_exceeded`, `build_failed`, `activation_failed`, `health_failed`, `stale_attempt`, `refused` | after `begin` (`core.go` Publish: the archive check, `diskSpaceLow`, the storage check; the lanes), ends the operation `failed` (`finishWith`) | yes | the stored error, again | a **new** key once the cause is fixed |
| `operation_cancelled` (409), a cancel of a running or queued operation | `cancel` (`store/operations.go`, `CancelOperation`; `RequestStop`) | yes (`cancelled`) | the cancel's answer, again | a **new** key if still wanted |
| `uncertain_result` (502) | the change ends `needs_attention` (`finishErr`) | yes | `operation_not_final` until a person resolves it | not by a retry: a person looks first |
| `rate_limited` (429) | the limiters in front of the handlers (`http.go`): per token and per person on an authenticated change, and per address on its failed authentications (`bearer`). An IPv6 client counts by its /64, an IPv4-mapped one as its IPv4 address | no | starts the change once the wait has passed | the same key after `Retry-After` |
| success (201, 200) | | yes | the stored receipt; no second change. One exception, for a publish: its admission runs before the archive is read, so a replay while the person is at their pending limit answers `429 capacity_exhausted` with `retry_after` until a place frees, then the receipt (never a second change) | none, or the same key after `retry_after` |

A sign-in refused per address (`limited`: device login, OAuth and web
sign-in) or by the gateway-wide cap on device logins started per minute
(`deviceStart`, `limiter="device_starts"`) is not a change and has no request
key to replay: wait the `Retry-After` seconds, then send the sign-in again.

The rule: a recorded key replays what the operation ended with, so a retry
with that key cannot succeed after a failure. Where the table says "no", the
same key is the right retry once the wait or the cause has passed.

### Retrying

The gateway never retries a change by itself: nothing in this version makes an
automatic second attempt, so `max_retries` (from `GET /v1/me/limits`) is not
used by any automatic path.

**Same key, the same change again.**

- After a dropped connection or an answer you did not read: the same key and
  the same body. You get the first attempt's receipt (if it succeeded), its
  error (if it failed), or `409 operation_not_final` while it is still going.
- After a refusal the table marks "no": the same key starts the change once the
  wait or the cause has passed.

**New key, a new attempt.**

- A change that ended `failed` or `cancelled` and that you still want, once its
  cause is fixed. The same key replays the failure.
- A change whose key answered `request_key_conflict`: a different change needs
  its own key.
- A change for which `stale_approval` was the answer: plan it again
  (`plan_change`, or `POST /v1/sites/{host}/plans`), get a new approval, then
  send the new change.

**Not retried blindly.**

- `stale_attempt`: a newer change serves; read it.
- `env_degraded` and reason `degraded`: a person looks first.
- `uncertain_result` and `needs_attention`: read the operation and the app
  first. The owner resolves the operation. `retry` is accepted only for an
  approved request (its sweep or a new yes runs it again); for a direct change
  the resolve is refused with `invalid_request` ("cannot be retried"), and the
  change is sent again with a new key after it is resolved as `failed`.
- `grant_denied` (403) and reason `grant_revoked`: the same token cannot
  succeed; a person mints a grant that covers the action and the app.
- `request_key_required` (400): not a retry; send a key.
- `app_env_protected`, `app_code_unreviewed` and `app_env_kind_conflict`: the
  step is a person's. [Error codes](/docs/errors.html) names it.

**Retry-After and retry_after.** A 429 `capacity_exhausted` or `rate_limited`
says when to come back in two places with the same number: the `Retry-After`
header and the body's `retry_after`, in seconds (`writeErr` in `http.go`;
`core_retry_after_test.go` asserts they agree). The number is set per refusal in
`core_quota.go`: 15 s for pending changes and uploads, 30 s for builds, 5 s for
the gateway's worker slots, 60 s for the app caps (the sum of CPU and memory),
5 min for `disk_space_low`. `app_build_busy` (503) carries 30 s
(`docs/errors.md`). `rate_limited` takes the wait from the limiter. A shortage
of the caps sum does not clear by waiting (its hint says what to do).
