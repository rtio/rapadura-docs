# Staff documentation overview

> **Authenticated staff section.** This section at `/docs/staff/` is served
> only to signed-in organization staff/organizers and the platform owner.
> Public member documentation (static hotsites on `rapadura.space`, public
> profiles, Explore and starter recipes) lives at [/docs/](/docs/).

As an organization organizer (staff), your account includes everything an
invited member can do plus higher project capacity and the staff lanes below.
Platform-owner cluster administration and infrastructure runbooks (`rapadurad`,
`docs/en/admin.md` and `docs/operations/*`) stay in the repository for the
platform owner.

## Organizer allowances and defaults

Live production defaults for an organizer account (`rapadura limits` shows
your exact numbers):

| what | member | organizer (staff) |
|---|---|---|
| retained projects (sites and apps together, deleted included) | 5 (`RAPADURA_MAX_SITES=5`) | **10** (`RAPADURA_ORGANIZER_MAX_SITES=10`) |
| bonus project slots | +1 first publish, up to +3 from invited newcomers | same (+1 first publish, up to +3 from invites) |
| container apps (`kind app`) | not enabled (`apps_allowed: false`) | **1** by default (`RAPADURA_APPS_MAX_PER_USER=1`) |
| default app caps | — | 512 MB RAM, 1 vCPU, 2048 MB `/data` disk, 256 PIDs |
| storage per user | 500 MB (`RAPADURA_MAX_BYTES_PER_USER_MB=500`) | 500 MB (owner can adjust per account) |
| max upload / archive size | 100 MB (`RAPADURA_MAX_ARCHIVE_MB=100`) | 100 MB |
| community Laravel site (`suite`) | no access | granted per app by the owner |

The platform owner has no project or app count cap (byte, file and rate
safeguards still apply).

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

Point your agent at `https://agents.rapadura.net/docs/staff/skill.md` (with
a staff or owner Bearer token if fetching directly) alongside the public
member skill at `/skill.md`.

```prompt
Check my Rapadura limits, apps allowance and which shared Laravel apps I can operate (show_limits, list_zones, list_apps). Report my current usage, caps and any pending approvals without making changes.
```

```prompt
Check the health of the community site (suite) using rapadura artisan: report the environment summary, whether maintenance mode is on, and whether any migration is pending. Do not change anything.
```

```prompt
Plan a publish of ./agenda as a php8.4 app on Rapadura. Check my agent grant, app limits and whether approval is required before uploading anything. Do not request secrets.
```
