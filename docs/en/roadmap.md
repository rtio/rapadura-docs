# What's next

This page exists so you do not look for what is not ready yet. Today rapadura
has **three lanes: static hotsites, WordPress sites and Laravel apps**
(see [WordPress sites](wordpress.md) and [Laravel apps](laravel.md)). Everything on the other pages works now.
What is listed here **does not exist yet**; if your agent tries, it gets
`not_found` or `invalid_request`.

## Shipped: WordPress lane and wp-cli

Subsites from blueprints, an application password for the REST API, and
policy-filtered `wp-cli` through the agent are live. Documentation is in
[WordPress sites](wordpress.md). Still missing on this lane: custom domains
for subsites (with approval).

## Shipped: artisan on the community site

The PHP com Rapadura site runs on Laravel, and `rapadura artisan` operates
it without SSH: inspection, caches and maintenance mode, within a policy and
with per-app access granted by the owner. See [Laravel apps](laravel.md).
Deploys keep going through the app's repository.

## Shipped: approvals and custom domains for static sites

Operations only the owner may allow stay pending until the owner approves
them on the `/approvals` page or with `rapadura approvals approve`. The
first one is live: `rapadura domain add` maps a domain you own to a
**static** hotsite. See [Administration](admin.md#approvals) and
[Rules and limits](rules.md#names). Custom domains for WordPress subsites
are still planned.

## Shipped: claude.ai connectors

The hosted MCP endpoint signs people in with OAuth, so claude.ai, Claude
Desktop and Claude Code connect without a token to paste. See
[Connecting your agent](agents-setup.md#3-hosted-mcp-nothing-to-install).

## Also planned

The list is empty for now. Ideas and requests go to the project's
[GitHub issues](https://github.com/rtio/rapadura/issues); the order follows
what the team needs most. Ask.
