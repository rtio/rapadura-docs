# Keeping the documentation current

Member and staff guides live in rtio/rapadura-docs. MkDocs builds the public site.
English and Portuguese member guides are under docs/en and docs/pt. Staff guides
have separate navigation under docs/staff and carry noindex. Reading a guide is
public. Performing a staff operation still requires the corresponding permission.

When changing behavior in rtio/rapadura, update both language guides here and
link the documentation change from the service pull request. Run the export
command from that service revision when the CLI changes. Review the generated
member and staff Markdown diffs and commit them here. Operator runbooks, the
recipe service contract, recipe source and published recipe revisions stay in
the private service repository.

Keep bundled images and icons under `theme/assets/`, which MkDocs publishes
at `/docs/assets/`. The edge serves `/docs/media/` from the legacy gateway
separately, so files bundled there do not reach readers through the docs image.

### Agent prompt examples

Every `prompt` example in the documentation must state five elements explicitly:

1. **Target**: name the concrete site, app, directory, file, operation ID,
   domain, or account scope.
2. **Allowed actions and boundaries**: state what the agent may do and what it
   must not touch (for example, *"Do not change anything else"*, *"Do not touch
   other apps"*, *"Never print or request secrets or credentials"*, *"Do not
   decide approvals or mark code reviewed"*).
3. **Human handoffs**: state when the agent must stop and hand off to a person
   — missing grants (`grant_denied`) and who can grant them, human-only steps
   (GitHub sign-in, secret entry, DNS verification records, approvals, code
   review), refused files, or `env_degraded`, `uncertain_result`, and
   `needs_attention` states (*"If X, stop and tell me ..."*).
4. **Required confirmations**: follow the confirmation boundary below and phrase
   confirmation unmistakably (for example, *"Ask for my confirmation
   before ..."*, *"Show me ... and wait for my confirmation before ..."*, or
   *"Do not apply it until I confirm"*).
5. **Completion conditions**: require verifying the outcome from receipts or
   operations (`succeeded` and live vs. `held`, `awaiting_approval`, or
   `queued`) and reporting the confirmed URL, version, revision, request ID, or
   exact error.

**Actions that ALWAYS require explicit human confirmation before executing**
(even when the person asked for them in the prompt):

- **Destructive or service-interrupting actions**: taking a site or app offline
  / deleting (`sites delete` / `delete_site`), detaching a custom domain
  (`domain remove` / `remove_domain`), putting the community site into
  maintenance mode (`artisan down`), or purging data.
- **Live code, deployment, or rollback changes**: creating/publishing or
  updating a live site or container app (`publish` / `publish_site`), rolling
  back a live site/app version (`rollback` / `rollback_site`), or rolling back
  an environment revision (`app env rollback`).
- **Live configuration, environment, cron, or public-visibility writes**:
  applying environment changes (`app env set|unset|import|apply-batch`,
  `artisan config:cache` on `suite`), changing scheduled jobs (`app cron set`),
  submitting custom-domain requests (`domain add`), claiming a permanent
  profile handle (`profile claim`), enabling `all` listing mode, or opting a
  site into Explore (`listing set`).
- **Local machine or client configuration changes during setup**: installing
  the CLI or editing local MCP configuration files.

**Actions where an extra confirmation step is NOT required** (target,
allowed-action boundaries, human handoffs, and completion conditions still
apply):

- **Read-only inspection and diagnostics**: `whoami`, `limits`, `agent grant`,
  `sites list|show`, `versions`, `logs`, `env list|history`, `ops show|list`,
  `approvals`, read-only `artisan`, and `profile show`.
- **Dry-run / plan-only prompts**: `plan_change`, `rapadura plan`, and
  `--dry-run` flows that inspect and display a plan without writing.
- **Non-destructive restores of a previously deleted site or app** to its
  retained last-live version (`sites restore` / `restore_site`) when explicitly
  requested by the person; the prompt must still forbid recreating a purged
  site or publishing new code, and hand off on `not_found`, `grant_denied`, or
  `uncertain_result`.

Never put secret values in a prompt or example. When a prompt sets a
maintenance-mode bypass word (`artisan down --secret=...`), explicitly warn
against reusing any password, token, or existing credential.

## Before review

Run `scripts/check.sh "$(mktemp -d)/context"` and review the generated site
in light and dark themes at desktop and phone widths. Check the language
switch, keyboard navigation and copy feedback. CI validates pull requests.
A successful push to main publishes the image to GHCR under two tags: the
commit, and a release tag `main-<commit time>-<commit>`. The cluster follows
the release tags, deploys the newest and pins it by digest. Publishing an
image needs no cluster credential.
