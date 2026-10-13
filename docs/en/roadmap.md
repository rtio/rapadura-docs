# What's next

This page exists so you do not look for what is not ready yet. Today rapadura
has **two lanes: static hotsites and WordPress sites**
(see [WordPress sites](wordpress.md)). Everything on the other pages works now.
What is listed here **does not exist yet**; if your agent tries, it gets
`not_found` or `invalid_request`.

## Shipped: WordPress lane and wp-cli

Subsites from blueprints, an application password for the REST API, and
policy-filtered `wp-cli` through the agent are live. Documentation is in
[WordPress sites](wordpress.md). Still missing on this lane: custom domains
for subsites (with approval), per-site plugin lists, and restore from the
CLI.

## Shipped: approvals and custom domains for static sites

Operations only the owner may allow stay pending until the owner approves
them on the `/approvals` page or with `rapadura approvals approve`. The
first one is live: `rapadura domain add` maps a domain you own to a
**static** hotsite. See [Administration](admin.md#approvals) and
[Rules and limits](rules.md#names). Custom domains for WordPress subsites
are still planned.

## Also planned

- **Immutable URL per version** (`name--v3.rapadura.net`) once wildcard
  certificates are in place.
- **Restore** a deleted site from the CLI.
- **claude.ai connectors** (OAuth sign-in) for people who do not want to
  install anything.

The order may change with what the team needs most. Ask.
