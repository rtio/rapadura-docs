# Troubleshooting

Every error carries a **stable code**, a message and, almost always, a hint.
The full list is in [error codes](../errors.md). These are the ones that
come up most.

## `not logged in` / `unauthorized`

You have not signed in on this machine, or the token expired or was revoked.
Run `rapadura login`.

## `not_invited`

Your GitHub user has not been invited yet. The sign-in left a request with
the administrator, and the message says whether it is still waiting or was
declined. Sign in again once it is approved; if it was declined, talk to
the administrator.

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

An organizer suspended your account (`forbidden`). Your browser sessions,
tokens and your agents' tokens do not work and you cannot sign in until they
resume it, whatever your GitHub membership says. Your sites and apps were not
touched. Contact an organizer; they resume it with
`rapadura admin resume <your-login>`.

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

- `archive_too_large`: the build is over the size limit. Shrink it.
  `rapadura zones` shows the limits.
- `quota_exceeded`: you keep as many projects as your allowance says, and
  nothing was created. The message names the maximum: "your project limit
  is 20 (sites and apps together)" or "your app limit is 3", with how many
  you keep and how many of those are deleted. A deleted project keeps its
  slot until the owner purges it, and so does a stopped app. Delete what
  you no longer need and ask the owner to purge it, which is what frees the
  slot; for more slots, ask an organizer of your community to take the
  request to the owner. `rapadura limits` shows your numbers and whether
  you are over after a reduction ([roles and allowances](admin.md#roles-and-allowances)).
- `storage_quota_exceeded`: the versions you keep on disk, across all your
  sites and deleted ones included, would pass your storage budget.
  `rapadura whoami --full` shows how much is in use. Publish a smaller
  build, or delete sites and ask the owner to purge them.

`capacity_exhausted` is a fourth thing: the shared hosts, or the CPU and
memory caps of your apps, are short for now. It does not mean your count is
used up, and freeing a slot does not fix it (see below).

## `disk_space_low`

The server's disk is at the free space it keeps for everyone; your publish
was refused before anything changed. Try again later. The administrator
sees it in the gateway log; tell them if it persists.

## `publish_in_progress`

An environment change holds this site's local lock. Wait and inspect its
outcome before submitting another change. General concurrent changes use
`operation_conflict` below. Other sites are not affected.

## Access, operations and configuration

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
Inspect the error and, if available, operation op_EXAMPLE for my agenda app using only this agent's permitted reads. Explain what is confirmed, what remains unknown and the next authorized step. Do not submit or repeat changes, decide approvals, resolve the operation or request secrets. If access is denied, explain the missing permission and who can grant it.
```

After a dropped response, the same change with the same request key retrieves
its recorded operation; a fresh invocation's default key is a new attempt.
An operation finished with `held` still waits for a person and is not live.
See [Operations](operations.md), [Plans](plans.md) and the full
[error reference](../errors.md).

## `publish_failed`

The server refused the configuration or the post-publish check failed. The
previous version is still live. Try again; if it persists, send the full
message to the administrator.

## `artisan_refused`

The artisan command would run code, change the database, the release or the
secrets, or it is not on the list. The usual cases:

- `tinker`: not available. Ask the app's maintainers for a command, or the
  administrator for what you need to know.
- `migrate`: migrations run by themselves with each deploy, after a database
  dump. `migrate:status` shows where they stand.
- `config:show`: it prints passwords. `about` shows the configuration without
  secrets.
- An abbreviation (`mig:st`, `tink`): write the command's full name.

The full list is in [Laravel apps](laravel.md#what-is-allowed).

## `not_found` for a Laravel app

You have no access to that app, or it does not exist (the answer is the
same). `rapadura artisan apps` lists yours; access is granted by the owner.

## The site does not open over HTTPS right after publishing

The first visit to a new address issues the certificate and can take 5 to 15
seconds. Reload. If it still fails after a minute, check
`rapadura sites show <name>` and tell the administrator.

## "command not found: rapadura"

The installer puts the binary in `~/.local/bin`. Add it to your PATH
(`export PATH="$HOME/.local/bin:$PATH"` in `.bashrc`/`.zshrc`) or call it by
its full path. On Windows see [Getting started](getting-started.md#2-install-the-cli).

## The agent says it cannot find the MCP server

Make sure `rapadura` is on the PATH the agent uses, or register it with the
binary's full path. Test in a terminal: `rapadura whoami` has to work before
MCP can.

## I want a site back after deleting it

While its files are kept, `rapadura sites restore <name>` brings it back
with the version that was live. If the answer is `not_found`, it was removed
for good; ask the administrator.
