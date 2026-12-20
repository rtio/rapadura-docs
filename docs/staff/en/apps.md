# Apps

> **For organizers.** Apps are for the organization's staff and organizers,
> not a feature of every member account. As an invited member you publish
> [static hotsites](/docs/en/getting-started.html) on `rapadura.space`, start
> from the [recipe gallery](/docs/en/recipes.html) and show your work on your
> [public profile and in Explore](/docs/en/profiles.html).

Rapadura also runs **apps**, such as Laravel, PHP, and Node apps.
Each app runs in its own isolated namespace and container on the Kubernetes
**tenants runtime**. Like a hotsite, it has its own `https://` address.
Publish it with `rapadura publish` and roll it back with `rapadura rollback`.
The platform builds the app in the tenants runtime, runs it under caps, and
keeps each version's source for rollback.

When you list an app on your public profile, it can appear in the profile's
[spotlight](/docs/en/profiles.html#the-spotlight) when it is among your first four projects, with a link to the live app.

To show the app in Explore, [opt it in separately](/docs/en/profiles.html#opt-a-project-into-explore).
Then [search for its title](/docs/en/profiles.html#find-projects-in-explore)
with **Project kind** set to **Apps**.

Signed-in members can [like the app](/docs/en/profiles.html#like-a-project)
once per account. One click on the heart adds or removes a like without
leaving the page. The profile and Explore share a public count. Neither
page lists who liked the app.

Apps are for staff. The owner turns the apps lane on. While it is off, every
command on this page returns `apps_unavailable`. At agents.rapadura.net, the
lane has been on since 2026-10-21.

## What you get

- **A runtime**: `php8.4` (Debian 13, PHP 8.4 FPM behind nginx, composer,
  node for the assets) or `node22` (Node 22). The platform owns the image;
  you ship your source, nothing else.
- **A build on the server**: `composer install --no-dev` when there is a
  `composer.json`, `npm ci && npm run build` when `package.json` has a
  `build` script (php8.4); `npm ci` (or `npm install`) and `npm run build`
  (node22). The build runs in a throwaway container with no access to the
  LAN, under its own memory, CPU and time caps (10 minutes).
- **A container per version**, started beside the old one, health-checked
  (it must answer on `/` with anything below 500, redirects inside the app
  followed: a 401 or a 404 is an app that is up; a 500 or a 503 keeps the old
  version serving and is reported),
  then switched; the old one is stopped only once the new one answers.
  The root filesystem is read-only; `/data` is yours (2 GB by default),
  `/tmp` is a tmpfs. **Caps**: 512 MB of memory, 1 vCPU, 256 processes.
  No capabilities, no new privileges, its own user namespace (root inside
  is nobody outside), a network of your own: another tenant's app is as
  far from yours as another server, and the LAN is unreachable.
- **Variables and secrets**: configuration you set with `rapadura app
  env` (listed with its values, given to the build) and secrets you set
  with `rapadura app secret` (never shown back, kept out of the build).
  The container gets both as environment variables.
- **Scheduled commands** (`rapadura app cron`), run inside your app's
  namespace as Kubernetes CronJobs, at least five minutes apart.
- **Logs**: what your app prints (`rapadura app logs`), read from the
  tenants runtime.
- **Versions**: every publish keeps its source; `rapadura rollback` runs
  the kept image again, or builds it again from the source if the runtime
  no longer has it. `rapadura versions` lists them.

Not (yet): custom domains on apps, a database server (SQLite in `/data`
is the default; a MariaDB sidecar is the owner's call, later), previews
per version.

## Create and publish

Check [your account's limits](index.md#organizer-allowances-and-defaults)
with `rapadura limits`. Creating an app requires both a free project slot
and a free container app slot. Access to a shared Laravel app is separate.

```prompt
Prepare to publish my ./agenda source as an app named agenda with the php8.4 runtime. Check this agent's access, app limits, and whether approval will be required first, and ask for my confirmation before creating or publishing the app. Do not request secrets, include .env or credential files, or change another app. If access is denied, limits block the publish, files are refused, or the result is uncertain, stop and tell me what failed and who needs to act. After I confirm, use a request key and follow the operation; if approval is required, report the built version and request ID without claiming it is live, and otherwise report the verified live URL and version from the receipt.
```

```sh
rapadura app create agenda --runtime php8.4
rapadura publish ./agenda --site agenda
```

You can also run `rapadura publish ./agenda --site agenda --create --runtime
php8.4`. The receipt shows the build time, the time until the container was
healthy, and the switch time:

```text
Agenda is live at https://agenda.rapadura.net (version 1).
  live: https://agenda.rapadura.net
  version: 1 (212 files, 0.9 MB)
  build: 41.3s in the tenants runtime, healthy after 1830 ms, switched in 620 ms
```

The CLI excludes `.git`, `node_modules`, and `vendor` when it packs the upload.
The server also refuses `.git` in an archive made elsewhere. The upload refuses
`.env*`, keys, and credential files. See [Rules and limits](/docs/en/rules.html). The build
recreates `vendor/` and `node_modules/`.

In [Sites](https://agents.rapadura.net/me/sites), apps appear alongside
hotsites. Check the state, version, last publish time, domains and, when
available, the size of the live version. On a phone, check the title or
alternate public address that matched your search before deleting or
restoring a project. Select its original hostname to manage it.

**Public** and **Private** describe sharing on static sites.
**Not yet published** means there is no current version to share. **Open live site**
opens a published public site or app in a new tab. Deleted projects have
no live link.

**Next** and **Previous** bring the new results into view and move keyboard
focus to the first site's hostname. Screen readers announce the range of
sites shown. The address keeps your filters and page, so you can reload
the list or go back from an app's details without losing your place.
Changing the search or a filter takes you to page one. If your page no
longer exists, you see the last available page.

**Sites** warns you when you reach or exceed your site limit. You can
still publish to existing apps and hotsites and restore deleted ones.
A hotsite uses only a project slot. Deleted projects still count toward
their limits until the Rapadura owner purges them.

### php8.4 and Laravel

Your `public/` is the document root (or the tree itself without one).
A Laravel app gets, at build time, `storage/` and `bootstrap/cache` linked
into `/data` (the image is read-only), and at start the directories made,
`DB_CONNECTION=sqlite` with `DB_DATABASE=/data/database.sqlite` unless
your environment says otherwise, `LOG_CHANNEL=stderr` (so `app logs` has
them), file cache and sessions, `QUEUE_CONNECTION=sync`, and `php artisan
migrate --force` when `database/migrations` exists (set the variable
`RAPADURA_MIGRATE=0` to stop that). Set `APP_URL` (a variable) and
`APP_KEY` (a secret) before the first visit:

```sh
rapadura app env set agenda APP_URL=https://agenda.rapadura.net
php artisan key:generate --show | rapadura app secret set agenda APP_KEY
```

### node22

`npm start` (or `node server.js`, `index.js`, `app.js`) with `PORT=8080`,
`NODE_ENV=production` and `DATA_DIR=/data`. Listen on `process.env.PORT`.

## Variables and secrets

An app's environment has two kinds of keys. Both reach the running
container as environment variables; they differ in who sees them, who
sets them and whether the build gets them.

| | variable | secret |
|---|---|---|
| for | configuration: `APP_URL`, `MAIL_HOST`, `MAIL_FROM_ADDRESS`, a feature flag | a password, a token, a private key, `APP_KEY`, a URL with a password in it |
| set by | you or your agent | you only: at a prompt, from a pipe, or on the secret page |
| listed | with its value | never with the value, to nobody (the owner included): you see a fingerprint, an agent only that it is set |
| the build step | gets it at the next publish (`VITE_*`, `NEXT_PUBLIC_*`) | never: built files are often public |

```sh
rapadura app env set agenda APP_URL=https://agenda.rapadura.net   # a variable
rapadura app env set agenda VITE_PUSHER_APP_KEY=4f2a1c --not-secret
rapadura app env unset agenda APP_URL

rapadura app secret set agenda MAIL_PASSWORD                # prompted, not echoed
pass show smtp | head -n1 | rapadura app secret set agenda MAIL_PASSWORD
rapadura app secret unset agenda MAIL_PASSWORD

rapadura app env list agenda      # every key: a variable's value, a secret's fingerprint
rapadura app secret list agenda   # the secrets only, and the secret page's address
```

```text
agenda.rapadura.net: 3 environment keys
KEY                  KIND      VALUE                        BY     WHEN
APP_URL              variable  https://agenda.rapadura.net  maria  2026-10-23 14:02
MAIL_PASSWORD        secret    fingerprint 3f9a1c0b2e4d     maria  2026-10-23 14:05
VITE_PUSHER_APP_KEY  variable  4f2a1c                       maria  2026-10-23 14:06
Applied: version 4 was redeployed with this environment.
```

**The secret page.** Use `https://agents.rapadura.net/apps/<host>/secrets`
to manage secrets in your browser. Sign in with GitHub and enter the name
and value. The page returns the fingerprint. An agent cannot use the page
with its token. When it needs a secret, it calls `request_app_secret` and
gives you the link with the name filled in, plus the CLI command. Paste the
value on the page, not into the conversation. Your `/me` page links each app
to its secret page. Each change redeploys the app. One sign-in can make at
most 10 changes per minute. After that, the page returns 429 "Too many
changes", tells you how long to wait, and changes nothing.

**Applied at once.** Every change is sealed in the gateway's store (both
kinds; only the gateway has the key) and handed to the server with the
whole environment; when a version is live, the same version runs again
in a new container with the new file, through the same health check and
switch. A variable's change reaches the built files (a Vite bundle) only
at the next `rapadura publish`; the receipt says so. When that redeploy
fails (the new container does not answer, or web refuses its block), the
new container is removed and the running one keeps serving as it was,
its scheduled commands included; the previous environment file is sent
back and checked (see "When it does not come up" below); the command
fails, the change stays stored as the desired environment, and the next
change applies the whole environment again.
A publish whose variables do not decrypt (a key the gateway no longer
has, after the owner changed it) fails before anything is built:
`app_env_unavailable` names the key, the version is `failed` in
`rapadura versions`, its upload is removed, and the server is not
touched; set the variable again (or ask the owner for the old key) and
publish again.

**During a publish.** A change made while a publish or rollback of the
app runs, before its new container starts (the upload, the build), is
stored and handed to the server, and that container starts with it: the
answer says so instead of "applied", and `rapadura app env history`
shows the revision `pending` until the new version is live, then
applied. If that version does not go live, the app keeps the
environment it had, the listing says the revision did not apply and
why, and the next publish or change applies it. A change made while the
new container is starting waits for the switch (seconds) and then
redeploys as usual. A change is never refused because a publish runs.

**Import a .env file.** `rapadura app env import agenda .env` sets the
variables of a file in one change: the gateway checks every key first and
writes all of them or none, makes one revision (`import 5 variables`) and
redeploys a live app once. The file has `KEY=value` lines, `export
KEY=value`, `#` comments and values in single or double quotes; nothing is
expanded (`${APP_NAME}` stays those characters), a value on more than one
line is refused (base64 it), and when a key is set twice the last line
wins. Secrets are never imported: a key that looks like a secret (the
rules below) or that is a secret of the app now does not leave your
machine, and the command lists each one at the end with `rapadura app
secret set agenda KEY`, which prompts for it. `--not-secret KEY,KEY`
vouches for public names, as for `env set`. `--prune` also removes the
app's variables that are not in the file (never a secret). `--dry-run`
shows what the import would set, leave as it is, remove and refuse, and
changes nothing. `-` reads the file from stdin. A refusal
(`app_env_import_refused`) lists every refused key with its reason.

```sh
rapadura app env import agenda .env --dry-run   # the plan; nothing changes
rapadura app env import agenda .env             # one revision, one redeploy
```

**A batch.** `PUT /v1/sites/{host}/env` (the MCP tool `apply_app_env`,
`rapadura app env apply-batch`) changes many keys, variables and secrets,
in one request. The body is `{"set": [{"key", "value", "kind"}], "unset":
[{"key", "kind"}], "not_secret": ["KEY"], "dry_run": false, "request_key":
"..."}`; a body with `variables` is the import of before and works as it
did. The single-key tools (`env set`, `env unset`, `secret set`,
`set_app_env`, `unset_app_env`) are a batch of one entry.

- **All or nothing.** Every entry is checked before anything is written:
  the key's form, the kind, who may set it (a secret is a person's; an
  agent's secret is refused with `forbidden`), the platform's reserved
  keys, the sizes, the limits of the whole environment after the batch
  (100 keys, 64 KiB) and the guard below. One refused entry refuses the
  batch (`app_env_import_refused` lists each one with its reason), and the
  desired configuration does not change: no key, no revision, no
  operation. `dry_run` answers the same plan and writes nothing.
- **One revision, one operation.** A batch that passes is one revision
  (`batch: set variable A, unset secret B`, names only) and one
  `env.apply` operation: the answer has the operation (`rapadura ops
  show`), and its plan names the variables with their values and the
  secrets by name only. A secret's value is in no plan, no progress note,
  no result, no audit row and no log line. A retry with the same
  `request_key` (or `Idempotency-Key`) returns the operation it made.
- **A no-op does nothing.** A batch whose result is the environment the
  app has already makes no revision and no restart, and answers
  `changed: false`. Setting a key to the value it has is such a change.
- **The guard is not the classifier.** A variable whose name looks like a
  secret's (`PASSWORD`, `TOKEN`, `KEY`...) or whose value is a URL with a
  password is refused. The guard only catches a mistake: it never decides
  what is confidential. The kind does: what you set as a secret is a
  secret whatever its name, and a variable is shown to everyone who
  manages the app whatever its value looks like. When a name only looks
  like a secret's and the value is public, `not_secret` (the entry's key
  in the list, `--not-secret KEY`) overrides the guard for that key; a
  URL with a password is refused regardless.

```sh
rapadura app env apply-batch agenda --set APP_URL=https://agenda.rapadura.net --unset OLD_FLAG --dry-run
rapadura app env apply-batch agenda --file .env.production --secret MAIL_PASSWORD --request-key deploy-42
```

```prompt
Prepare a dry-run batch to set APP_URL to https://agenda.example.com and remove OLD_FLAG on my agenda app. Check this agent's grant and show the plan without applying it; do not request or change secrets or touch any other app. Explain any approval needed, and if a grant is missing or a key is refused, stop and tell me who needs to grant or fix it. Report the exact dry-run plan and wait for my confirmation before applying anything.
```

**Three pointers.** The environment has three pointers. Every response and
`rapadura app env list` show them under `state`:

- `desired`: the newest revision.
- `applied`: the revision the apps lane confirmed.
- `healthy`: the last revision that passed its health check.

They agree (`in_sync`) when the last change worked. When a stored change did
not apply, `desired` is ahead (`pending`). The app does not run the stored
environment; `rapadura app env apply` tries again. A database from before the
pointers returns the newest applied revision for all three. The history
(`env history`) keeps its text per revision.

**Verified, not only written.** The apply of a live app succeeds only when
the apps lane, read back after the switch, reports that the container that
serves started with the environment file that was applied (the file's
SHA-256 is stamped on the container as a label) and the container answered
below 500 at the switch. The scheduled commands run inside that same
container, so a redeploy that switched covers them. The answer says
`verified: {container_env, fingerprint, healthy}`; the two values are keyed
tags of the file's SHA-256, equal when the container runs what was applied
(the digest itself would let a reader of the operation test guesses of a
weak secret). The tenants runtime must be at least protocol 2 (its agentd reports the
fingerprints); an older one fails the apply rather than skip the check.

**When it does not come up.** If the run, the switch or the verification
fails after the tenants runtime took the new file, the gateway sends the environment
applied before back and verifies it the same way. Then the app serves the
previous revision, the operation fails with reason `health_failed` or
`activation_failed`, and its result says that revision was sent back; the
new revision stays stored as `desired`. The call answers with the error;
the failed operation, with its progress, is in the operations list for the
app. If sending back fails too, the
state is **degraded**: the operation fails with reason `degraded` (error
`env_degraded`), the history and the listing say so, and nothing says
"restored". Until a person has looked and applied a revision that passes
(`rapadura app env apply`, or `rollback`), every other change is refused
with `env_degraded` (409). A change an agent filed and a person approved in
the meantime is closed the same way, with the words "nothing ran": the
repair is a revision of its own, so the agent asks again afterwards and the
new request is decided against the environment as it is.

```prompt
Inspect the environment state and most recent operation for my agenda app. Report the desired, applied, and healthy revisions. Do not change anything, retry the write, or reveal secrets. If access is denied, tell me which grant is missing; if the result is uncertain or degraded, explain the evidence and what the platform owner needs to inspect.
```

**History and rollback.** Every change (a set, an unset, an import, a
batch, a rollback) is a revision of the whole environment: the gateway keeps the
last 50 per app, plus older revisions needed by the running environment or recovery,
sealed like the keys, each with what changed (`set
variable APP_URL`, `unset secret MAIL_PASSWORD`, never a value), who,
when, and whether it applied. A rollback puts every key of a revision back
with its kind and value, redeploys a live app, and is a revision itself,
so you can undo it the same way. Before it writes anything the gateway
opens every value of the revision with the keys it holds; a value that did
not open when the revision was made (the sealing key changed) refuses the
rollback with `env_rollback_unreadable`, which names the keys. Setting them
again does not clear it, because the unreadable value stays in that revision
for good: roll back to a revision made after the keys were set (the history
lists them), or set the keys by hand and carry on from the environment you
have. A rollback never puts back part of a revision.

```sh
rapadura app env history agenda       # the revisions; * marks the one applied now
rapadura app env rollback agenda 3    # revision 3 back, redeployed
```

Only you roll back, never an agent's tools: a rollback can remove a secret
or turn it into a variable again. `list_app_env` with `history: true`
shows your agent the revisions, and it gives you the command.

`rapadura app env apply agenda` sends the environment as the gateway keeps
it to the apps lane again and redeploys a live app, as a revision
`apply`: yours, never an agent's.

**The community site.** The same commands take `suite`, the community
site's Laravel app, as the name: its variables and secrets go into a block
of its `.env`, a member's change waits for the owner, and some keys are the
owner's alone. See [Laravel apps](laravel.md#variables-and-secrets-of-the-community-site).

**The fingerprint** is the first 12 hex digits of the value's SHA-256:
`printf %s "$value" | sha256sum` tells you whether it is the value you
meant, and a new fingerprint tells you it changed. The CLI and the secret
page show it to you; an agent's tools do not (they say who set the secret
and when), since twelve digits of an unsalted hash let someone test
guesses of a weak password.

**What this does not cover.** Your app's code reads its environment. An agent
that can publish code to the app can therefore reach its secrets through that
code. Secret values stay out of the tools, API, listings, logs, and builds.
Those protections cannot make deployed code trustworthy. An agent's code
waits for you on an app with secrets; see the next section.

**The rules.**

- A variable never replaces a secret (`app_env_kind_conflict`): remove
  the secret first (`app secret unset`). A secret may replace a variable;
  the receipt says the kind changed.
- A variable that looks like a secret is refused (`app_env_looks_secret`):
  a name with `PASSWORD`, `PASS`, `PWD`, `SECRET`, `TOKEN`, `PRIVATE`,
  `CREDENTIAL(S)` or `APIKEY` as a word, or one that ends in `KEY`. When
  the value is public (a publishable key), say so with `--not-secret`. A
  URL with a password in it is a secret whatever you say.
- `app env set KEY` without `=value` is refused: before secrets had their
  own command it prompted for one, and a habit must not turn a secret into
  a visible variable.
- `app secret set KEY=value` is refused: the command line lands in your
  shell history, in `ps` and in an agent's transcript.
- `PORT`, `RAPADURA_APP` and `RAPADURA_VERSION` are the platform's;
  `RAPADURA_MIGRATE` is yours.
- Keys are `A-Z`, digits and `_`; a value is one line of at most 4 KiB
  (base64 a certificate). At most 100 keys. `app secret set` refuses a
  pipe of more than one line rather than keep the first: `head -n1` when
  the first line is the value (as with `pass`), `base64 -w0` when the
  whole is.

## Your agents and your secrets

The token determines whether a request is from your agent. Run `rapadura
agent list` to see your agents' tokens. A script with your own login token
acts as you. An agent with its own token follows the rules below.

To check a change, open [Activity](https://agents.rapadura.net/me/activity).
Under **Actions by you and your agents**, **Actor type** shows whether
Rapadura recorded a person or an agent. **Via** shows the channel, such as
`cli` or `mcp`. Either field can say **Not recorded** even when the other
has a value. A browser sign-in can show `web` with no recorded actor type.

An agent can be steered by what it reads: a web page, an issue, a file
in a repository. On an app with a secret, new code from an agent could
read that secret and send it away. So, once an app has **at least one
secret**, these requests from your agents (MCP: `rapadura mcp` or a
connector such as claude.ai) **wait for your decision**:

- a publish (`publish_site`): the gateway keeps the upload as a version
  with the status `pending`. It builds an image first, in isolation with
  variables only and no runtime secrets, then waits for approval before
  starting or promoting that image. The live version stays live;
- a list of scheduled commands with a command the app does not run yet
  (`set_app_cron`). To remove a job or to move its schedule does not wait;
- **each change to the environment**: `set_app_env`, `unset_app_env`, and
  an import from an agent's channel. Nothing is written until you decide.

Why the environment too: it steers the app's code, and it says where the
code sends your secrets. `NODE_OPTIONS=--import=data:text/javascript,...`
makes Node run the code in the value when the app starts, so it can read
every secret and send it away; `LD_PRELOAD`, `PHPRC`, `PYTHONPATH`,
`BASH_ENV` or `PATH` do the same for other runtimes. And without any code:
an agent that sets `MAIL_HOST` to its own server makes your app send your
`MAIL_PASSWORD` there when it logs in to send mail (the same for
`DB_HOST`, `REDIS_HOST` or a `*_URL`). No list of names can catch the
second case, so every change from an agent waits.

The agent receives a receipt with the request number, a command for you,
and the page. Approve only what you asked your agent to do. An environment
request shows each variable it sets and its value, plus each variable it
removes. Check where each host or URL points.

```sh
rapadura approvals                 # what waits, with what each request holds
rapadura approvals approve 12      # promote the recorded image if its plan still holds
rapadura approvals deny 12         # do not promote; remove the held source
```

[Operations](https://agents.rapadura.net/me/operations) shows a compact list
of recent operations. Held changes, pending approvals, failures and
operations that need attention appear first. Select the action name to see
the details and follow progress.

If a link has an invalid or repeated filter, correct the marked field.
Enter one hostname in **Full hostname** or select one exact state in
**Operation state**. Any valid filter stays in place. Choose
**Filter operations** to apply the correction or **Clear filters** to
start over.

- For **Built, waiting for approval**, choose `succeeded`. The build finished
  with reason `held`. This publish did not make the version live.
- For **Waiting for approval**, choose `awaiting_approval`. The operation
  needs approval before it can run.

If you started the change, the details show how to cancel it before it
starts or ask it to stop at the next safe point. Completed work stays in
place. If the operation needs attention, check the progress and contact
the Rapadura owner before trying again.

For owner recovery commands, use `rapadura admin` in the gateway pod
and `rapadurad admin` on the devbox. The member download has no
`admin` command.

In **Operations**, select **Review request #12** for the example above.
For **Waiting for owner approval**, use **Track request #12** to check the
status. Both links open [Requests](https://agents.rapadura.net/me/requests)
at `/me/requests?request=12`. Without a number, **Open Requests** shows
the list. Only the Rapadura owner can decide an owner request, using
**Review owner request #12** or **Open owner review** to open
[Approvals](https://agents.rapadura.net/approvals).

If the page fails to load after you submit a decision, select **Reload this page**.
It keeps the current valid request number or **Operations** filters.
Check whether Rapadura recorded the decision before submitting it again.

**Requests** checks your current access and brings the matching number into
view. For an agent's change you can decide, **Linked request** marks the
row under **Code from your agents** even if the number also appears in
**My requests**. If the marker is in **My requests**, read the result
there. You have no decision to make on that request.

If the check fails, decisions stay disabled. Select
**Check current requests** and verify the result before trying again. For
a missing or invalid number, see [Follow a request](../../en/troubleshooting.md#follow-a-request).

Opening a link never selects or submits a decision. Compare the number,
app and exact change with the receipt, especially if several builds target
the same app. You or the platform owner can select **Approve** or **Deny**
and confirm. Agents cannot approve or deny requests.

- **Approve** promotes the image recorded at upload, through the health
  check and switch; it does not rebuild it. The exact plan is checked again:
  a changed live version, environment, secrets or jobs makes the approval
  stale (`stale_approval`), so nothing is promoted. Request a new plan and
  approval. A missing recorded image is stale too; publish a new version
  rather than silently rebuild the approved one. Only legacy held versions
  from before images were recorded are built on approval, with a log note.
  See [Plans](plans.md#an-approval-is-bound-to-its-plan). A held change to the environment is made
  as your own change: the same checks (if a key became a secret in the
  meantime, the request fails with that reason), one revision such as
  `set variable MAIL_HOST (approved #12)`, and the redeploy.
  **If the app is busy** when you approve a publish (another publish or
  change of it is running, or the server's build slot stays taken), the
  request stays approved. The response, **Requests** and the audit log
  explain the delay. Rapadura retries every minute and applies the change
  as soon as it can under your approval. Select **Try now** in **Requests**
  or approve again to retry immediately. **Deny** drops the request.
- **Deny** marks the version `denied` and removes its source. A held job
  list never runs, and a held change to the environment is not made.
  An isolated build may already have run; denial prevents promotion.
- **Nobody decides in 7 days:** the request is denied in the same way. An
  approved request that still could not be applied by then is dropped in
  the same way, and its result says why.
- **Delete or purge the app:** its open requests are denied.

**Before the first secret: review what your agents made.** While an app
has no secret, nothing waits: your agent can make the app, publish it and
schedule its jobs. Then the agent asks you for a secret
(`request_app_secret`). The secret would go to that code at once, and
nobody has read it. So the gateway knows who made each version and each
job, and who reviewed it: your own publishes and jobs are reviewed by you
when you make them, and an agent's that you approve are reviewed by you
when you approve them. A secret waits until the live version and every
job are reviewed (`app_code_unreviewed`, also on the secret page):

```sh
rapadura versions agenda           # AGENT and REVIEWED for each version
rapadura app cron list agenda
rapadura app review agenda         # you read it: the live version and the jobs are reviewed by you
rapadura app secret set agenda MAIL_PASSWORD
```

A version or a job from before anyone recorded who made it has the review
state `unknown`, not `reviewed`, and waits for a review the same way;
`rapadura versions` and `list_versions` show `review_state`. The owner can
cover an app's old code with a named, expiring exception
(`rapadurad admin exception add`; see [Plans](plans.md#review-states-and-named-exceptions)):
then the app says it runs under an exception, which is not a review.

```prompt
Show the live version, scheduled jobs, review states and pending requests for my agenda app. Explain what I need to review before adding a secret. Do not mark code reviewed or decide requests. Never ask for the secret value; provide the protected entry link when appropriate.
```

`rapadura app review agenda --version 3` marks nothing unless version 3
is still the live one. Only you review: from an agent's channel the
gateway answers 403. With `agent-code allow` (below) a secret does not
wait for a review.

**What never waits.** Your own publishes (the CLI, the API) run at once,
also while a request waits; they do not touch the pending version.
`rapadura rollback` and `rapadura sites restore` run code that ran in the
app before, and do not wait (a rollback to a pending version is refused:
approve it instead). An agent's `rollback_site` to a version that an
agent published and nobody reviewed is refused on an app with a secret
(`app_code_unreviewed`); you can roll back to it yourself. Your own variables and secrets, the listings of the
environment and its history, `request_app_secret` (it writes nothing) and
deletes do not wait. An app without a secret never waits.

**Turn it off for one app.** If you trust your agents with an app's
secrets:

```sh
rapadura app agent-code agenda allow   # your agents' code runs at once
rapadura app agent-code agenda ask     # back to the default
```

Only you can change this setting. The gateway returns 403 to an agent that
tries. The receipt for your first secret on an app reminds you of this.
`show_site` tells an agent the setting (`app.agent_code`) and whether its
code will wait (`app.code_gate`).

## Scheduled commands

```prompt
Inspect my agenda app's current scheduled jobs and plan a job named schedule that runs php artisan schedule:run every five minutes while preserving all other jobs. Show me the proposed job list and any approval requirement, and wait for my confirmation before applying it. Do not touch other apps, request secrets, or decide an approval yourself. If access is denied or the plan is refused, stop and tell me what is needed. After I confirm, apply the list with a request key, follow the operation, and report whether it applied or is awaiting my approval.
```

```sh
rapadura app cron set agenda schedule "every 5m" -- php artisan schedule:run
rapadura app cron set agenda report "daily at 03:30" -- php artisan report:send
rapadura app cron list agenda
rapadura app cron unset agenda report
```

Schedules: `hourly`, `daily`, `weekly`, `every Nm` (N from 5 to 1440),
`every Nh` (1 to 24), `daily at HH:MM`. The command runs inside the live
container as the app user, with a ten-minute limit; at most 10 jobs. A
Laravel app's scheduler is the one job above.

## Logs, versions, rollback, delete

```prompt
Show the last 50 log lines and retained versions of my agenda app using only this agent's permitted reads. Identify the live version and each version's review state. Do not change the app, touch other apps, or reveal secrets. If access is denied or logs are unavailable, stop and tell me which grant is missing and who can update it.
```

```prompt
Plan a rollback of my agenda app to version 3. Explain its review or approval requirements and what the rollback cannot undo, and do not apply it until I confirm. Do not change any other app, publish new code, or reveal secrets. If version 3 is unreviewed, unavailable, access is denied, or the result is uncertain, stop and tell me what I or the platform owner need to do. After I confirm, run the rollback with a request key, follow the operation, and report the confirmed live version and outcome from the receipt.
```

```prompt
I want to take my agenda app offline. Check this agent's permissions first, explain what deletion retains (versions, environment, and /data until the platform owner purges it), and ask for my confirmation before deleting it. Do not purge anything or touch any other app. If access is denied or the deletion fails, stop and tell me the error and who needs to act. After I confirm, delete agenda with a request key, follow the operation, and report the confirmed offline status and how I can restore it.
```

```prompt
Restore my deleted agenda app if its retained files still exist and this agent has permission. Use a request key; do not recreate a missing app, publish new code, or touch any other app. Follow the operation and report the confirmed live version and URL from the receipt, or if the app was purged, access is denied, or the result is uncertain, stop and report the refusal and who needs to take the next authorized step.
```

```sh
rapadura app logs agenda -n 200     # what the container printed, newest last
rapadura versions agenda
rapadura rollback agenda 1
rapadura sites delete agenda --yes  # stopped on the server, a 410 page at the address, everything kept
rapadura sites restore agenda       # the last live version runs again
```

An app's logs are its owner's: the tenants runtime checks too that the app
is yours before reading its logs, and answers `not_found` (404) otherwise,
like any app that is not yours. They start when the app was placed on the
runtime (its first build, environment change or scheduled command): an app
that takes the name of one the owner purged never sees that app's lines, and
has none until then.

A deleted app keeps its versions, its environment and its `/data` until
the owner purges it (`rapadurad admin purge-site`), which removes the
images and the data for good. Deleted apps count against your app allowance
(1 by default) and your organizer project allowance (10 by default).

### What a rollback does not undo

A rollback puts an earlier version's **code** back: the kept image runs
again, or is built again from the source if the server no longer has it. It
does not reverse what the newer code did:

- **Migrations.** The php8.4 image runs `php artisan migrate --force` at
  every start, so a rollback to older code runs it on the schema the newer
  code left, and the next start migrates again. A migration the newer
  version ran is not reversed. Plan for it: write migrations that older code
  can live with, and take a copy of `/data` before a risky one.
- **A migration that fails.** The container does not start (it exits and
  the switch's health check fails), so the previous version keeps serving
  and the receipt says the new one is not live. What the failed migration
  already changed stays changed. `RAPADURA_MIGRATE=0` in the environment
  skips the migrations; then they are yours to run.
- **Data and the outside.** `/data` (SQLite, uploads) belongs to the app,
  not to a version. Mail sent, payments taken and calls made to other
  services are not undone by any rollback.

Every receipt and `rapadura plan` carry the same statement: `recovery` has
`code`, `data` and `external`. See [Plans](plans.md).

## Caps

The owner can raise an app's caps within the server's ceiling (4 GB, 4
vCPU, 20 GB, 1024 processes, up to 3 replicas); they apply on the app's
next publish or rollback:

```sh
rapadura app caps agenda --memory 1024 --cpus 2 --disk 4096 --replicas 2
```

### Multi-replica HA (`--replicas 2..3`)

Setting `--replicas` above `1` distributes pod replicas across cluster nodes
behind a round-robin/failover `tenants-ingress` proxy, protected by a
`PodDisruptionBudget` (`minAvailable: 1`) and `RollingUpdate`
(`maxUnavailable: 0, maxSurge: 1`):

- **Requirements**: a running managed PostgreSQL database (`db.provision`),
  zero active `.sqlite*` files on `/data` (run `rapadura app db migrate-sqlite`
  first), and HA release distribution on the tenants runtime (`app_ha`).
- **Quota accounting**: per-tenant CPU/memory caps (`RAPADURA_MAX_CPUS_PER_USER`,
  `RAPADURA_MAX_MEMORY_MB_PER_USER`) and runtime admission budgets multiply
  `cpus` and `memory_mb` by `--replicas`.
- **Ephemeral `/data` and Cloudflare R2**: multi-replica pods do **not**
  mount a shared persistent `/data` PVC (`emptyDir` per pod). Move user
  uploads and shared mutable assets to external object storage (e.g. Cloudflare
  R2 using `FILESYSTEM_DISK=s3`, `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY`,
  `AWS_BUCKET`, `AWS_ENDPOINT`, `R2_*` via `rapadura app env` / `secret`).

## Managed PostgreSQL databases and one-off commands

Apps can attach an owner-gated managed PostgreSQL database (`db.provision`),
counting toward both the lane budget and the app owner's per-tenant CPU/memory
caps (`256 MiB / 0.5 vCPU / 2048 MiB` by default, up to `1024 MiB / 1 vCPU /
4096 MiB`).

- Provisioning (direct for the platform owner; owner approval request for
  staff or agents) automatically injects `DB_CONNECTION`, `DB_HOST`, `DB_PORT`,
  `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD`, and `DATABASE_URL` into the
  container runtime environment and never into the build step.
- Those seven keys become platform-managed: `env set`, `secret set`, `unset`,
  `apply-batch`, `import`, and `rollback` refuse to overwrite or remove them,
  and attaching a database refuses if any of those keys are already set on the
  app.
- Deleting an app stops the database workload while retaining its PVC and row;
  restoring restarts the database before bringing the app live; purging removes
  all database objects and stored credentials.
- Active staff apps (`/data`, including consistent SQLite copies via
  `VACUUM INTO`, and any running managed PostgreSQL database via
  `pg_dump --format=custom`) are backed up daily off-cluster to encrypted restic
  storage. While an app is soft-deleted, its last off-cluster snapshot stays
  retained; once purged by an owner, snapshots age out under normal retention.

```sh
rapadura app create agenda --runtime php8.4 --db postgres --rationale "need transactional storage"
rapadura app db create agenda --memory 512 --cpus 0.5 --disk 2048
rapadura app db status agenda --size
rapadura app db caps agenda --memory 512 --cpus 1 --disk 4096   # owner only; disk cannot shrink
rapadura app db rotate-password agenda
rapadura app db dump agenda -o agenda.dump                     # verified SHA-256 + byte stream; person only
rapadura app db sqlite agenda                                  # inspect SQLite files and quarantines in /data
rapadura app db migrate-sqlite agenda --create-schema          # fenced cutover: verify rows, PKs, SHA-256, pg_dump, quarantine
rapadura app db cleanup-sqlite agenda --confirm-backup         # owner only after soak window (default 24h)
rapadura app run agenda -- php artisan migrate --force
```

## Agents

The MCP tools mirror the CLI: `create_app`, `publish_site` (with
`runtime` when creating), `list_app_env`, `set_app_env` and
`unset_app_env` (variables), `request_app_secret`, `list_app_cron`,
`set_app_cron`, `show_app_db`, `request_app_db`, `run_app_command`, and the
hotsite tools `list_versions`, `rollback_site`,
`site_logs`, `delete_site`, `restore_site` on an app. `list_zones` says
whether the lane is on (`apps.enabled`) and which runtimes exist.

Agents need explicit opt-in grant actions for managed databases and one-off
commands (`db.read`, `db.request`, `app.run`), and any app with a managed
database enables the agent code gate just like a user secret. On an app with a
secret or managed database, `publish_site`, a `set_app_cron` with a new
command, `run_app_command`, `set_app_env` and `unset_app_env` wait for your decision ([Your
agents and your secrets](#your-agents-and-your-secrets));
`list_approvals` shows the requests.

No tool takes a secret's value, and no tool removes a secret.
`request_app_secret` takes the name and answers with the secret page's
link and the command for you to run (and, when code an agent made is not
reviewed, that you review it and run `rapadura app review` first); once
you have, `list_app_env` shows the key as a secret with who set it and
when. `list_versions` shows `by_agent` and `reviewed` for each version.
Who is an agent is the token's, not the tool's: `rapadura mcp` runs on an
agent token of its own (it asks for one the first time it starts), the
token your MCP client got when you connected it (the OAuth sign-in of
claude.ai, Claude Desktop or Claude Code) is one too, and an agent token
on any route, the REST API included, cannot set or remove a secret, see
a fingerprint or decide a request, and does only what its grant covers
(`rapadura agent grant`, [Connecting your agent](/docs/en/agents-setup.html)). Your own
login token is you with any client name or route, so a program you run
with it is you; give a program its own token with `rapadura agent create`.
