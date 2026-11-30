# Keeping the documentation current

The change author updates the affected guides in the same change as the
behavior. The reviewer checks the instructions against policy and tests.
The release operator verifies what was published.

## Public, staff, and internal boundaries

Documentation is split into three surfaces with strict boundaries:

1. **Public member docs (`/docs/`)** — source in `docs/` (`en/`, `pt/`,
   `index.md`, `setup.md`, `agents.md`, `errors.md`, `llms.txt`, `skill.md`,
   plus generated `docs/cli/`). Built by `make docs` / `rapadurad docs build`
   and served publicly by `rapadura-docs`. Covers member capabilities only:
   static hotsites on `*.rapadura.space`, profiles, Explore, starter recipes,
   AI agents/MCP, rules/quotas, and member CLI commands (`app` and `artisan`
   are excluded from public `docs/cli/`).
2. **Authenticated staff docs (`/docs/staff/`)** — source in `docs/staff/`
   (`en/`, `pt/`, `index.md`, `llms.txt`, `skill.md`, plus generated
   `docs/staff/cli/`). Built by `make docs-staff` / `rapadurad docs build
   --staff`, packaged into the gateway image under
   `/usr/local/share/rapadura/staff-docs/<version>`, and served by the gateway
   (`RAPADURA_STAFF_DOCS_DIR`) only to authenticated staff/organizers and
   owners (`Core.IsStaff`), with `Cache-Control: private, no-store` and
   `X-Robots-Tag: noindex, nofollow`. Covers container Apps (`rapadura app`),
   Community Laravel (`rapadura artisan` and env), operations, plans, recipe
   services, and staff CLI commands (`app`, `artisan`, `ops`, `plan`,
   `approvals`). Never packaged into `rapadura-docs`.
3. **Internal repository & operator docs** — `README.md`, `AGENTS.md`,
   `docs/en/admin.md`, `docs/pt/admin.md`, `docs/operations/*`,
   `docs/security-upgrade.md`, `docs/documentation-maintenance.md`, and
   `infra/*/README.md`. Excluded from public `/docs/` exports by
   `internal/docsite/site.go` (`isPublicExcluded`). The visual design system
   specifications and standalone HTML specimens live outside this repository in
   [rtio/rapadura-design](https://github.com/rtio/rapadura-design) and are
   published at `https://design.rapadura.net/`.

## When behavior changes

- Authentication or permissions: update both connection guides, the
  ownership matrix, `setup.md`, `agents.md` and `skill.md` (and
  `docs/staff/skill.md` / `docs/staff/llms.txt` when staff access or
  staff-only features change). Keep human-only actions distinct from agent
  grants and shared-app membership.
- Tools or commands: update the central [agent inventory](agents.md),
  affected examples and `llms.txt`. Link to the inventory instead of
  repeating a manually maintained tool count. CLI reference is generated
  from `cmd/rapadura` (member commands into `docs/cli/`, staff commands into
  `docs/staff/cli/`).
- Publishing or approvals: explain build, promotion, exact plans, stale
  approvals and held results consistently in the app (`docs/staff/`) and
  agent guides.
- Operations or configuration: update state, retry-key, cancellation and
  recovery instructions, including [error guidance](errors.md) and
  `docs/staff/en/operations.md`. Saved, applied and healthy configuration are
  different facts.
- Update English and Portuguese essential task guidance together. Label
  an English-only reference `(EN)` when linked from Portuguese.
- Each user task needs a practical agent `prompt` example or a direct link
  to its canonical example. Keep the copy button available; the text can
  stay collapsed. Every `prompt` example must satisfy the rules in
  [Agent prompt examples](#agent-prompt-examples) below, and never put secret
  values in a prompt or example.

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

Run the documentation link checks (both public and staff) and renderer tests.
For renderer or authz behavior changes, add a regression that fails without
the change. Link checks catch missing files and anchors. They do not establish
that prose matches the product. Review examples against the relevant
implementation and tests, including refusal and uncertain-result paths.

Build both public and staff docs from disposable output directories:
`make docs` runs the frontend renderer before promoting the selected public
output or recipe history, and `make docs-staff` renders the staff subtree with
`--base-path /docs/staff/`. The CLI regenerates `docs/cli/` and
`docs/staff/cli/` (both git-ignored). Never hand-edit the generated CLI
reference. Inspect rendered English and Portuguese pages, language fallbacks,
`noindex` metadata on staff pages, and prompt controls. Verify copying
collapsed multiline text, keyboard use and clipboard failure. Run the
repository's required checks before committing; report unavailable checks.

## At release

Use the normal release process and the release's version/gateway settings.
Public `/docs/` deploys through `rapadura-docs` (`infra/k8s/frontend-sync.py`
or `make docs && make deploy-docs`); `/docs/staff/` ships inside the gateway
image (`web-lane-runtime.yml` + `infra/k8s/web-lane/successor.py`) and needs
the `/docs/staff` route in `deploy/edge/Caddyfile`.
After an authorized deployment, fetch representative public HTML/raw pages,
`/skill.md`, `/llms.txt`, and generated CLI reference, and verify `/docs/staff/`
returns `302`/`401` anonymously, `403` for a regular member, and `200` with
`noindex, nofollow` and `private, no-store` for an organizer/owner. Compare
them with the released source and build; record statuses and the docs version.
Delivery parity does not prove runtime behavior or the accuracy of every
instruction. Keep that verification boundary in the release record.
