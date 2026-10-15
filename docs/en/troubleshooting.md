# Troubleshooting

Every error carries a **stable code**, a message and, almost always, a hint.
The full list is in [error codes](../errors.md). These are the ones that
come up most.

## `not logged in` / `unauthorized`

You have not signed in on this machine, or the token expired or was revoked.
Run `rapadura login`.

## `not_invited`

Your GitHub user has not been invited yet. The sign-in left a request with
the administrator, and the message says whether it is still waiting or was
declined. Sign in again once it is approved; if it was declined, talk to
the administrator.

## `login_unavailable`

GitHub login is switched off on the gateway at the moment. Ask the
administrator for a token and use `RAPADURA_TOKEN`, or wait.

## `slug_taken`, `slug_reserved`, `invalid_slug`

The name exists, is reserved or has an invalid character. Use lowercase
letters, digits and single hyphens, and pick another name. See
[Rules and limits](rules.md#names).

## `archive_forbidden_file`

The folder contains a file that cannot go up: server-side code (`.php` and
similar) or secrets (`.env`, keys). The message lists each one. Publish only
the build output directory, or remove the files. There is no override.

## `archive_too_large` / `quota_exceeded`

Over the size limit or the number of sites. `rapadura zones` shows the
limits. Shrink, delete an old site, or ask the administrator for more.

## `publish_failed`

The server refused the configuration or the post-publish check failed. The
previous version is still live. Try again; if it persists, send the full
message to the administrator.

## `wp_refused`

The `wp-cli` command stepped outside the policy: it reaches the network,
another site, another account or a file on the server. The message says why
and almost always carries a hint. The usual cases:

- `post create file.html` or `media import ./photo.jpg`: the path would be
  read on the server. Use `--post_content="$(cat file.html)"` and, for
  images, the REST API or a URL.
- `user update` to change a password: use `rapadura wp password <site>`.
- `plugin install`, `theme install`: ask the administrator.

The full list is in [WordPress sites](wordpress.md#what-is-allowed).

## `artisan_refused`

The artisan command would run code, change the database, the release or the
secrets, or it is not on the list. The usual cases:

- `tinker`: not available. Ask the app's maintainers for a command, or the
  administrator for what you need to know.
- `migrate`: migrations run by themselves with each deploy, after a database
  dump. `migrate:status` shows where they stand.
- `config:show`: it prints passwords. `about` shows the configuration without
  secrets.
- An abbreviation (`mig:st`, `tink`): write the command's full name.

The full list is in [Laravel apps](laravel.md#what-is-allowed).

## `not_found` for a Laravel app

You have no access to that app, or it does not exist (the answer is the
same). `rapadura artisan apps` lists yours; access is granted by the owner.

## The menu I created in WordPress does not show up

The network's theme is a block theme and does not use `wp menu` menus.
Create a `wp_navigation` post; see [Recipes: WordPress](recipes-wordpress.md#5-top-menu).

## The site does not open over HTTPS right after publishing

The first visit to a new address issues the certificate and can take 5 to 15
seconds. Reload. If it still fails after a minute, check
`rapadura sites show <name>` and tell the administrator.

## "command not found: rapadura"

The installer puts the binary in `~/.local/bin`. Add it to your PATH
(`export PATH="$HOME/.local/bin:$PATH"` in `.bashrc`/`.zshrc`) or call it by
its full path. On Windows see [Getting started](getting-started.md#2-install-the-cli).

## The agent says it cannot find the MCP server

Make sure `rapadura` is on the PATH the agent uses, or register it with the
binary's full path. Test in a terminal: `rapadura whoami` has to work before
MCP can.

## I want a site back after deleting it

While its files are kept, `rapadura sites restore <name>` brings it back
with the version that was live (WordPress sites come back with all their
content). If the answer is `not_found`, it was removed for good; ask the
administrator.
