# What's next

This page exists so you do not look for what is not ready yet. Today rapadura
has **one lane: static hotsites**. Everything on the other pages works now.
What is listed here **does not exist yet**; if your agent tries, it gets
`not_found` or `invalid_request`.

## WordPress lane on the rapadura.net multisite

rapadura.net is a WordPress multisite. The next step is creating hotsites
**inside it**, for people who prefer editing content in WordPress to
generating HTML:

- `rapadura wp create <name> --blueprint event` creates a `name.rapadura.net`
  subsite from a blueprint (event, meetup, course, blank) with pages and a
  menu already in place.
- The receipt carries a WordPress **application password** scoped to that
  subsite, for the agent to use the REST API (pages, media, menus).
- Switching themes and enabling plugins is limited to a list the
  administrator approves, which the multisite itself enforces.
- Mapping a custom domain to the subsite, with the administrator's approval.

## wp-cli through the agent

`wp-cli` remains the most practical tool for working on a WordPress site, so
it will work **through the CLI**, pinned to your subsite and your user:

```sh
rapadura wp <name> -- post create --post_title "Schedule" --post_status publish
rapadura wp <name> -- menu item add-post main 42
rapadura wp <name> -- option update blogdescription "Sobral Meetup"
```

The gateway pins `--url` and `--user`, executes without a shell under a time
and memory limit, and allows by list: `post`, `page`, `term`, `menu`,
`media`, `option`, `comment`, `widget`, `transient`, `cron`, `rewrite flush`,
`cache flush`, `search-replace` on the site's own tables, `export`, `import`,
and `user` restricted to the site's members. Anything not on the list is
refused with an explanation, notably `eval`, `eval-file`, `shell`, `db`,
`config`, `core`, plugin and theme install or delete, `site`, `network`,
`super-admin`, and global flags that load code or change identity. Unknown
commands stay blocked until the administrator allows them.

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
