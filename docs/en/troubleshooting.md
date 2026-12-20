# Troubleshooting

Every error carries a **stable code** and a message. Most also include a hint.
This page covers common errors. See [error codes](../errors.md) for the full list.

## Get help

For access, membership, or publishing problems, use the
[documented support contact](assistant-pages.md#availability-and-help).
Include your GitHub username and the operation ID when available. Never
send tokens, credentials, or secret values.

## `not logged in` / `unauthorized`

You have not signed in on this machine, or the token expired or was revoked.
Run `rapadura login`.

## `not_invited`

Your GitHub user has not been invited yet. Sign-in sent a request to the
administrator. The message says whether it is waiting or was declined. Sign in
again after approval. If the request was declined, talk to the administrator.

On a gateway that admits the members of a GitHub organization, two more
messages can appear. *"Accept your GitHub organization invitation, then try
again."* means the organizer invited you but the invitation is still
pending: accept it on GitHub, then sign in again. *"Community hosting needs
organizer approval."* means you are not an active member of the
organization; ask an organizer for an invitation, or wait for the request
the sign-in filed.

## `login_unavailable`

GitHub login is switched off on the gateway at the moment. Ask the
administrator for a token and use `RAPADURA_TOKEN`, or wait.

The same code, with *"We could not check your membership. Please try again."*,
means GitHub did not answer the organization-membership check (it was slow,
rate limited or refused the request). Nothing was created and nothing was
decided about you; sign in again in a moment. From the CLI that means running
`rapadura login` again, because the one-time GitHub code of the first try is
already used.

## "Your access is paused"

An organizer or administrator suspended your account (`forbidden`). Your
browser sessions, tokens and your agents' tokens do not work and you cannot
sign in until they resume it, whatever your GitHub membership says. Your
sites were not touched. Contact the administrator to have access resumed.

## `slug_taken`, `slug_reserved`, `invalid_slug`

The name exists, is reserved or has an invalid character. Use lowercase
letters, digits and single hyphens, and pick another name. See
[Rules and limits](rules.md#names).

## `archive_forbidden_file`

The folder contains a file that cannot go up: server-side code (`.php` and
similar) or secrets (`.env`, keys). The message lists each one. Publish only
the build output directory, or remove the files. There is no override.

## `archive_too_large` / `quota_exceeded` / `storage_quota_exceeded`

Three different limits, three different fixes:

- `archive_too_large`: the build is over the 100 MB archive size limit.
  Shrink it. `rapadura zones` shows the current limits.
- `quota_exceeded`: you keep as many sites as your allowance says (5 by
  default for members, plus earned bonus slots), and nothing was created.
  A deleted site keeps its slot until the owner purges it. Delete what you
  no longer need and ask the owner to purge it, which is what frees the slot;
  you can also earn `+1` slot on your first publish and up to `+3` from
  inviting newcomers who join ([Rules and limits](rules.md#limits)).
  `rapadura limits` shows your numbers and bonus slots.
- `storage_quota_exceeded`: the versions you keep on disk, across all your
  sites and deleted ones included, would pass your 500 MB storage budget.
  `rapadura whoami --full` shows how much is in use. Publish a smaller
  build, or delete sites and ask the owner to purge them.

`capacity_exhausted` is a fourth thing: the shared gateway slots or rate
limits are busy for now. It does not mean your site count is used up, and
freeing a slot does not fix it (see below).

## `disk_space_low`

The server has reached its reserved free disk space. Your publish was refused
before anything changed. Try again later. The administrator can see this in the
gateway log. Tell them if it persists.

## `rate_limited`

Too many requests in a short time. Wait the seconds in the `Retry-After`
header (the hint says the same) and try again. The gateway counts sign-in
requests and attempts with an invalid token per address; an IPv6 address
counts as its whole /64, so switching addresses inside the same network does
not renew the budget. An IPv4-mapped IPv6 address (`::ffff:203.0.113.7`)
counts as the IPv4 address it carries, not as a /64. Logins started across
the whole gateway also have a per-minute ceiling: when many people sign in
at once, `rapadura login` may ask you to wait a few seconds.

## `publish_in_progress`

An environment change holds this site's local lock. Wait and inspect its
outcome before submitting another change. General concurrent changes use
`operation_conflict` below. Other sites are not affected.

## Access, operations and configuration

[Operations](https://agents.rapadura.net/me/operations) shows a compact list
of recent operations. Held changes, pending approvals, failures and
operations that need attention appear first. Select the action name to see
the details and follow progress.

If you started the change, the details show how to cancel it before it
starts or ask it to stop at the next safe point. Completed work stays in
place. If the operation needs attention, check the progress and contact
the Rapadura owner before trying again.

### Check before submitting again

If the page fails to load, a previous submission may still have gone
through. Select **Reload this page**. It keeps the current valid request
number in **Requests** or the filters in **Operations**. Check the status
of that request or operation before trying again.

If a link has an invalid or repeated filter, **Operations** waits to load
results. Correct the marked field. Any valid filter stays in place.
In **Full hostname**, enter a single host such as `meetup-sobral.rapadura.space`
without `https://` or a path. In **Operation state**, choose one state
from the list. Select **Filter operations** to apply the correction or
**Clear filters** to remove both filters.

### Find a change waiting for approval

**Operation state** matches the exact state. Choose a state and select
**Filter operations**.

- For **Waiting for approval**, choose `awaiting_approval`. The operation
  needs approval before it can run.
- For **Built, waiting for approval**, choose `succeeded`. The build
  finished with reason `held`. This publish did not make the version live.

### Follow a request

In **Operations**, follow the link with the request number on your receipt.
For example, **Review request #12** opens
[Requests](https://agents.rapadura.net/me/requests) at
`/me/requests?request=12`. For **Waiting for owner approval**, use
**Track request #12** to check the status on the same page. Without a
number, **Open Requests** shows the list.

**Requests** checks which requests your account can see, brings the matching
number into view and marks it **Linked request**. If the number appears
twice, the marker goes to the row where you can decide. Opening the link
never selects or submits a decision. A person must confirm it.

Only the Rapadura owner can decide a request marked
**Waiting for owner approval**.
The owner uses **Review owner request #12** or, without a number,
**Open owner review** to open [Approvals](https://agents.rapadura.net/approvals).

If you can't find a decision, read the message at the top of **Requests**.

- *"Request #12 is in My requests. There is no decision for you on this
  request."* Read the status and result in **My requests**.
- *"Request #12 is no longer in your current requests."* Check the number
  against your receipt. Another request for the same site may be a different
  change.
- *"This link has an invalid request number."* Reopen the request from
  **Operations**.

If the check fails, decisions stay disabled. Select **Check current requests**
and verify whether an earlier submission went through before trying again.

### Who performed an action?

Open [Activity](https://agents.rapadura.net/me/activity) and look under
**Actions by you and your agents**. **Actor type** tells you whether Rapadura
recorded a person or an agent. **Via** shows the channel. Either field can
say **Not recorded** even when the other has a value. A browser sign-in
can show `web` under **Via** and **Not recorded** under **Actor type**.

### Check an error

Use the diagnostic prompt below for any row, without credentials or secret
values. The agent can inspect only what its grant permits.

| Code | Meaning | Safe next step |
|---|---|---|
| `agent_token_required` | A personal token was used on hosted MCP | The person connects through OAuth or mints a dedicated agent token. Never paste the login token; see [setup](agents-setup.md#3-hosted-mcp-nothing-to-install). |
| `client_outdated` | An old local MCP client uses a personal token | The person runs `rapadura update` (or the installer) and restarts the agent; local MCP obtains an agent token. This is not a lost login or a missing permission. |
| `grant_denied` | App/action access is missing, the token expired, or agent changes are disabled | Inspect the grant. Its person can mint a suitable replacement; the administrator controls whether agent changes are enabled. Do not bypass the refusal. |
| `operation_conflict` | Another operation holds this site | Follow the named operation (`rapadura ops show` or `wait`) and inspect its outcome. An agent's reads remain grant-filtered. |
| `capacity_exhausted` | A pending/build/upload/worker or resource limit was reached | Inspect `rapadura limits` / `show_limits`; wait the supplied `retry_after` when applicable. Aggregate CPU/memory caps may require lower allocations or an owner decision; waiting alone may not help. |
| `stale_approval` | The artifact/configuration changed, or the recorded image is gone | Request a new plan and human approval. A missing image needs a new publish; never silently rebuild or force the old approval. |
| `env_degraded` | The new configuration failed and restoring the previous one was not confirmed | Inspect history and the operation; a person repairs/applies a valid revision. Do not claim restoration or keep changing the app. |
| `uncertain_result` | The worker's answer and checks could not establish what happened | Read the operation and stop writes. The platform owner inspects the runtime and resolves `needs_attention`; cancelling or blindly retrying does not establish the result. |

```prompt
Inspect the error and, if available, operation op_EXAMPLE for my meetup-sobral site using only this agent's permitted reads. Explain what is confirmed, what remains unknown and the next authorized step. Do not submit or repeat changes, decide approvals, resolve the operation or request secrets. If access is denied, explain the missing permission and who can grant it.
```

After a dropped response, the same change with the same request key retrieves
its recorded operation; a fresh invocation's default key is a new attempt.
See the full [error reference](../errors.md). Staff/organizers can also read
the detailed operations and plans guides in [/docs/staff/](/docs/staff/).

## `publish_failed`

The server refused the configuration or the post-publish check failed. The
previous version is still live. Try again; if it persists, send the full
message to the administrator.

## `forbidden` on container apps or `not_found` on the community Laravel site

Check `rapadura limits` for container app slots and `rapadura artisan apps`
for access to the community Laravel site. An organizer can have one kind
of access without the other. Ask the platform owner for the one you need.

## The site does not open over HTTPS right after publishing

The first visit to a new address issues the certificate. This can take 5 to 15
seconds. Reload the page. If it still fails after a minute, check
`rapadura sites show <name>` and tell the administrator.

## "command not found: rapadura"

The installer puts the binary in `~/.local/bin`. Add it to your PATH
(`export PATH="$HOME/.local/bin:$PATH"` in `.bashrc`/`.zshrc`) or call it by
its full path. On Windows see [Getting started](getting-started.md#2-install-the-cli).

## "unknown command"

Errors like `unknown command "update" for "rapadura"` or
`unknown command "agent" for "rapadura"` come from the CLI binary on your
machine before any request reaches the gateway. They mean your installed CLI
is older than `v0.19.0` (which added `rapadura update` and newer subcommands).

Check your version with `rapadura --version` (or `rapadura -v`) and reinstall
with the installer:

```sh
curl -fsSL https://agents.rapadura.net/install.sh | sh
```

Reinstalling replaces only the binary and keeps your existing login and
configuration. On Windows, download the latest release manually from
<https://agents.rapadura.net/dl/> as described in
[Getting started](getting-started.md#2-install-the-cli). After updating,
restart any agent that runs `rapadura mcp`.

## The agent says it cannot find the MCP server

Make sure `rapadura` is on the PATH the agent uses, or register it with the
binary's full path. Test in a terminal: `rapadura whoami` has to work before
MCP can.

## I want a site back after deleting it

While its files are kept, `rapadura sites restore <name>` brings it back
with the version that was live. If the answer is `not_found`, it was removed
for good; ask the administrator.
