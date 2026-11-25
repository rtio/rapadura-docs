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
   `internal/docsite/site.go` (`isPublicExcluded`).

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
  stay collapsed. Check targets, allowed actions, human handoffs, required
  confirmations and completion conditions. Never put secret values in a
  prompt or example.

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
