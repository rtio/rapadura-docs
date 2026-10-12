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

## Also planned

- **Approvals.** Sensitive operations (deleting someone else's site, mapping
  a domain, raising a quota) pause until the administrator approves on a
  dedicated page. Day-to-day publishing never asks.
- **Immutable URL per version** (`name--v3.rapadura.net`) once wildcard
  certificates are in place.
- **Restore** a deleted site from the CLI.
- **`_redirects`** for simple redirects on static sites.
- **claude.ai connectors** (OAuth sign-in) for people who do not want to
  install anything.

The order may change with what the team needs most. Ask.
