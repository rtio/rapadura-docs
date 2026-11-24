# What's next

Rapadura has three lanes: static hotsites, apps, and artisan on the community
site. See [Apps](apps.md) and [Laravel apps](laravel.md). The other guides
describe what works now. This page records shipped changes and features that
are still planned. An agent that tries an unavailable feature gets `not_found`
or `invalid_request`.

## Removed in 0.10.0: the WordPress lane

rapadura no longer creates WordPress sites. The lane on the rapadura.net
multisite only ever held sample content, and nobody on the team created a
site there, so it was retired instead of carried along. Gone with it:
`rapadura wp` (`create`, `blueprints`, `credentials`, `password`, and
`rapadura wp <site> -- …`), `rapadura admin wp-account` and
`rapadura admin wp-plugins`, and the MCP tools `list_blueprints`,
`create_wp_site`, `wp_cli`, `wp_credentials` and `wp_reset_password`
(see the [current tool inventory](../agents.md)). A project that needs PHP or a database is not a hotsite;
since 0.13.0 it can be an app (below), and the community site keeps its own lane.

## Shipped: artisan on the community site

The PHP Com Rapadura site runs on Laravel, and `rapadura artisan` operates
it without SSH: inspection, caches and maintenance mode, within a policy and
with per-app access granted by the owner. See [Laravel apps](laravel.md).
Deploys keep going through the app's repository. Since 0.13.1 `db:show` is
refused: it printed the database connection URL as it is.

## Shipped: apps in containers (0.13.0) and their secrets (0.14.0)

Since 0.13.0 staff run code of their own, a Laravel or plain PHP app or a
Node app, in a container of its own (on the tenants VM then, in the
cluster since 2026-11-21), published and
rolled back like a hotsite (`rapadura app create`, then `rapadura
publish`). Since 0.14.0 an app has two kinds of environment: variables
(`rapadura app env`) and secrets (`rapadura app secret`). You set a
secret in the browser or at a CLI prompt; it is never shown back, never
given to the build and never passes through your agent. See
[Apps](apps.md).

## Shipped: approvals and custom domains for static sites

Operations only the owner may allow stay pending until the owner approves
them on the `/approvals` page or with `rapadura approvals approve`. The
first one is live: `rapadura domain add` maps a domain you own to a
**static** hotsite. See [Administration](admin.md#approvals) and
[Rules and limits](rules.md#names).

Since 0.7.0 an uninvited GitHub sign-in files a **request to join** on the
same page, and the owner hears about every new request on Telegram and by
email. See [Administration](admin.md#requests-to-join) and
[Notifications](admin.md#notifications).

Since 0.8.0 the same page ends with **usage statistics** and insights, also
available as `rapadura admin stats`; see [Administration](admin.md#usage).

Since 0.9.0 everyone has a **personal page**, `/me`: their sites, the
machines and agents holding a token in their name, what their agents did
and what the policy refused, and their requests; see
[Getting started](getting-started.md#your-page).

## Shipped: claude.ai connectors

The hosted MCP endpoint signs people in with OAuth, so claude.ai, Claude
Desktop and Claude Code connect without a token to paste. See
[Connecting your agent](agents-setup.md#3-hosted-mcp-nothing-to-install).

## Also planned

Possible future app features include custom domains, a database server
(a MariaDB sidecar, subject to the owner's decision), and previews per
version. See [Apps](apps.md). Send other ideas and requests to the
administrator. The team sets the order according to its needs.
