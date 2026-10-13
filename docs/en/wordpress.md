# WordPress sites

Besides static hotsites, rapadura creates **WordPress sites** inside the
`rapadura.net` multisite. It is for people who prefer editing content in
WordPress, or for an agent that builds the site through the REST API and
`wp-cli`.

Each site is a **subsite** `name.rapadura.net`. Your WordPress account can
administer the sites assigned to you. Available themes and plugins are the
ones the administrator enabled on the network; today the theme is Twenty
Twenty-Five.

See [Recipes: WordPress](recipes-wordpress.md) for content, menus, footer
and images using the current gateway policy and wp-admin.

## Create

```sh
rapadura wp blueprints
rapadura wp create meetup-sobral --blueprint event --title "Meetup Sobral" --email you@example.com
```

- `--blueprint`: `blank` (just the site), `event` (home, schedule, speakers,
  venue, registration), `meetup`, `course`. Pages come with placeholder text
  for the agent to replace. Except for `blank`, the blueprint also sets up
  the top menu and the footer and deletes WordPress's "Sample Page" and
  "Hello world!".
- `--email`: needed the first time only. It becomes your WordPress account's
  email and is remembered.

The answer carries the address, the `wp-admin` URL, your WordPress login,
and an **application password** shown exactly once. It gives your agent REST
API access as your WordPress user on **every network site that user can
access**, including sites assigned later. Selecting a site when creating
the credential does not restrict its scope. Treat it like a token; if it
leaks, revoke it in your WordPress profile.

## Edit through the REST API

With the login and the application password any HTTP client works:

```sh
curl -u "yourlogin:xxxx xxxx xxxx xxxx xxxx xxxx" \
  https://meetup-sobral.rapadura.net/wp-json/wp/v2/pages
```

Creating pages, uploading images, and building menus is a matter of
endpoint; the API documentation is WordPress's own. WordPress checks your
user's permissions for each request. Do not share this credential with an
agent that should have access to only one of your sites.

## Edit through wp-cli

The gateway accepts a small set of validated commands after `--`, pinned to
your site and verified WordPress user. Write the command and subcommand
first, then positional arguments, then options in `--name=value` form.
Do not pass `--url`, `--path` or `--user`; the gateway sets them.

```sh
rapadura wp meetup-sobral -- post list --post_type=page --format=json
rapadura wp meetup-sobral -- post create --post_type=page --post_title="Sponsors" --post_status=publish
rapadura wp meetup-sobral -- post update 4 --post_content="$(cat schedule.html)"
rapadura wp meetup-sobral -- option update blogdescription "PHP community of Ceará"
rapadura wp meetup-sobral -- plugin list --format=json
```

With `--json` you get `stdout`, `stderr` and `exit_code` separately. Failed
commands return a generic error so helper output cannot disclose credentials.

### What is allowed

- `post list`, `post get`, `post create`, `post update`, with restricted fields
  and options. Creation supports `post` and `page` types; file input, arbitrary
  metadata, author changes, and arbitrary query options are refused.
- `option get` and `option update` for `blogname` and `blogdescription` only.
- `plugin` and `theme` inspection: `list`, `get`, `status`, `is-active`,
  `is-installed`.

Everything else, including unknown options or alternate option spellings, is
refused. User management, network/site settings, plugin/theme activation/deactivation,
imports, exports, cache operations, and search-replace are not available through
this gateway. Use the REST API or wp-admin for supported content operations;
ask the server administrator for network changes. The old plugin allowlist
configuration does not enable gateway plugin changes.

## Logging into wp-admin

Your WordPress account starts without a known password. To use the browser:

```sh
rapadura wp password meetup-sobral
```

Shows a fresh password once. It is your user's password across the network
(you only have access to your own sites). Change it in your profile if you
like.

## New credentials

```sh
rapadura wp credentials meetup-sobral
```

Mints another application password for your network user, with access to
every site available to that user. Older ones keep working until you revoke
them in your WordPress profile. Logging out of Rapadura or revoking a
Rapadura token does not revoke WordPress application passwords.


## Taking a site offline

```sh
rapadura sites delete meetup-sobral --yes
```

The site is **archived**, not deleted: visitors see a notice, the content is
kept, and `rapadura sites restore meetup-sobral` brings it all back.
Retained sites still occupy quota until an owner purges them.

## Limits and caveats

- WordPress sites have no versions and no `rollback`; history is WordPress's
  own revisions.
- Upload space per site is the network's (100 MB today).
- Only the `rapadura.net` domain for now. Custom domains and
  `phpcomrapadura.org` for WordPress sites come later, with approval.
- WordPress audit entries record safe operation metadata. Argument values
  and passwords are omitted. Keep credentials out of command arguments,
  chat, and shared logs.
