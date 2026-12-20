# Staff documentation overview

> **Public guides for staff capabilities.** Anyone can read this section.
> Running the operations it describes still requires the corresponding staff
> or organizer access and agent grants. Member guides are at [/docs/](/docs/).

Organizers can do everything an invited member can do. Check your account's
limits and grants before creating a container app or using the community site.
Platform-owner cluster administration and infrastructure runbooks (`rapadurad`,
`docs/en/admin.md` and `docs/operations/*`) stay in the repository for the
platform owner.

To use your staff account in the browser, open the [sign-in page](https://agents.rapadura.net/auth/login), select **Continue with GitHub**, and choose the account with staff access. If the workspace shows your personal account, select **Switch GitHub account** in the sidebar first.

New static pages start private, including those created by an assistant.
Open the page in [Sites](https://agents.rapadura.net/me/sites) and choose
**Copy private link**. Anyone with that link can view and forward it without
signing in. The same link follows updates and rollbacks. Choose **Make public**
to open the current version and future updates to everyone. This change leaves staff apps and existing public sites as they are.

## Organizer allowances and defaults

Check **Overview** in the workspace for your limits. Run `rapadura limits`
to compare them with current usage. Each container app counts toward
both the site limit and the app limit.

In `rapadura whoami --full --json`, `max_apps` is the maximum number of
container apps you can keep. For members and organizers, `0` means no app
slots. For the platform owner, `0` means unlimited. The owner also has
no site limit. Upload and file size limits still apply.

Check **Laravel apps** or run `rapadura artisan apps` to see which shared
apps you can use. The owner grants access separately for each one.

These are the default allowances for members and organizers.

| what | member | organizer (staff) |
|---|---|---|
| retained projects (sites and apps together, deleted included) | 5 (`RAPADURA_MAX_SITES=5`) | **10** (`RAPADURA_ORGANIZER_MAX_SITES=10`) |
| bonus project slots | +1 first publish, up to +3 from invited newcomers | same (+1 first publish, up to +3 from invites) |
| container apps (`kind app`) | not enabled (`apps_allowed: false`) | **1** by default (`RAPADURA_APPS_MAX_PER_USER=1`) |
| default app caps | — | 512 MB RAM, 1 vCPU, 2048 MB `/data` disk, 256 PIDs |
| storage per user | 500 MB (`RAPADURA_MAX_BYTES_PER_USER_MB=500`) | 500 MB (owner can adjust per account) |
| max upload / archive size | 100 MB (`RAPADURA_MAX_ARCHIVE_MB=100`) | 100 MB |
| community Laravel site (`suite`) | no access | granted per app by the owner |

## Guides in this section

- [Apps](apps.md): create and publish PHP 8.4, Laravel or Node 22 containers
  on the Kubernetes **tenants runtime**, manage variables and secrets,
  schedule cron jobs, inspect logs, roll back, and review or approve
  agent-proposed changes.
- [Community Laravel site](laravel.md): run policy-filtered `rapadura artisan`
  commands on `suite` (`https://phpcomrapadura.org`) and propose environment
  updates with owner approval.
- [Operations and request keys](operations.md): operation states
  (`awaiting_approval`, `queued`, `running`, `succeeded`, `failed`,
  `cancelled`, `needs_attention`), `held` builds, safe retries with
  `Idempotency-Key` / `request_key`, and cancellation.
- [Plans](plans.md): preview exact plans (`rapadura plan` / `plan_change`),
  digest-bound approvals, `stale_approval`, image promotion, and review states.
- [Recipe services](recipe-services.md): setup, permissions and operating
  limits for experimental contact forms and trivia rooms.
- [Staff CLI reference](../cli/rapadura.md): generated reference for
  `rapadura app`, `rapadura artisan`, `rapadura ops`, `rapadura plan`, and
  `rapadura approvals`.

## Prompts for staff agents

Point your agent at `https://agents.rapadura.net/docs/staff/skill.md`
alongside the member skill at `/skill.md`. Reading either guide needs no token;
performing a staff operation still requires the appropriate access.

```prompt
Check my Rapadura limits, apps allowance, and which shared Laravel apps I can operate (show_limits, list_zones, list_apps, list_approvals). Report my current usage, caps, and any pending approvals. Read only: do not change anything or reveal credentials or secrets. If apps_allowed is false, an app is unavailable, or a grant is missing, stop and tell me which permission or organizer access I need to request from the platform owner.
```

```prompt
Check the health of the community site (suite) using only read-only rapadura artisan commands (about and migrate:status): report the environment summary, whether maintenance mode is on, and whether any migration is pending. Do not change configuration, toggle maintenance mode, run migrations, touch other apps, or reveal secrets. If access is denied (not_found or grant_denied) or artisan_unavailable is returned, stop and tell me that the platform owner needs to grant access or check the service.
```

```prompt
Plan a publish of ./agenda as a php8.4 app named agenda on Rapadura. Check this agent's grant, my app limits, and whether approval will be required, and report the plan without creating the app or uploading anything. Do not request secrets, decide approvals, or touch any other app. If a grant is missing, my app allowance is full, or ./agenda contains forbidden files, stop and tell me what I or the platform owner need to fix or grant before I confirm a publish.
```
