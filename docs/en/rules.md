# Rules and limits

## What can go in a hotsite

You can publish static files such as HTML, CSS, JavaScript, images, fonts,
PDF, and JSON. The server serves the files as-is. Media and code files are
cached for one week. A `404.html` file at the root becomes the error page.

**Redirects.** A `_redirects` file at the root, one rule per line,
`source target [301|302]`. Exact paths only, no wildcards:

```
/2019/   /                                   301
/        https://www.sympla.com.br/event     302
```

The server never serves the file itself. If a line is invalid, the publish
fails and lists the errors.

**Nothing runs on the server.** `.php`, `.cgi`, `.py`, `.sh` and similar
files are refused at upload time, and even if one slipped through the server
answers 404 for them. This is deliberate: hotsites are static. A project
that needs PHP or a database is not a hotsite: make it an [app](apps.md),
your own code in a container (SQLite in its volume; there is no database
server yet).

**Secrets are refused.** `.env`, keys (`.pem`, `.key`, `id_rsa`), `.ssh` and
`.aws` folders, `wp-config.php` and the like block the whole publish, with
the list of what was found. The fix is to publish only the build output
directory, never the repository root.

Rapadura skips `.git`, `node_modules`, `.cache`, and `vendor` directories
without a notice.

## Names

- A hotsite is `name.zone`. New sites are created under `rapadura.space`;
  sites created earlier under `rapadura.net` or `phpcomrapadura.org` keep
  their address. `rapadura zones` lists them.
- The name is 1 to 63 characters: lowercase letters, digits and single
  hyphens. No `--`, accents or dots.
- Reserved names (`www`, `mail`, `panel`, `agents`, `api`, `blog`, `admin`
  among others) and names already used by another site on the server are
  refused. That includes the community's own sites and the platform's
  services, which are not hotsites (`legacy.phpcomrapadura.org`,
  `sidequest.rapadura.net`, `stats.rapadura.net` and the like): the
  administrator keeps that list on the server.
- A recently deleted name is held for restore; choose another.

**Custom domain.** A static hotsite can also answer at a domain you own,
like `www.myevent.com.br`. Ask with `rapadura domain add <site> <domain>`
(or the `request_domain` tool): the request waits for the owner's approval,
and the reply says which DNS record to create (an `A` record pointing at the
edge). After approval the certificate is issued on its own at the first
visit. `rapadura domain list` and `rapadura domain remove` need no approval.
Static sites only for now. Refused: names under `rapadura.space`,
`rapadura.net` or `phpcomrapadura.org` (that is a site, not a domain), names already used by
another site on the server, and anything beyond lowercase letters, digits,
hyphens and dots.

## Limits

| what | default |
|---|---|
| retained projects per person, sites and apps together (including deleted ones) | 20 for a member; the owner can give an account its own count |
| size per site | 500 MB |
| size per file | 100 MB |
| files per site | 20,000 |
| versions kept | 20 (older ones are pruned; the live version never) |
| storage per person | 5 GB: every version kept on disk, across all your sites, deleted ones included |
| free disk the server keeps | 10 GB: a publish that would eat into it is refused, nothing changes |

`rapadura zones` shows the current values. `rapadura whoami --full` and the
`/me` page show your storage use. Ask the administrator if you need more.

### Earning extra project slots

The retained-site limit counts sites and apps together, and two things add to
it for you:

- **Publish your first project.** One extra slot, once. Publishing again,
  rolling back or restoring earns nothing more.
- **Invite someone who then joins.** `rapadura invite <github-login>` records
  the invitation; when that person joins Rapadura you earn one slot, up to a
  ceiling (5 by default). Sending the invitation earns nothing by itself, and
  it gives the person no access: they join through the organization like
  everyone else. A login that already has an account, your own, or one
  someone else invited first is refused, and each newcomer counts once.
  `rapadura invite --list` shows invitations still waiting and
  `rapadura invite --withdraw <login>` takes one back.

These slots widen the total only. The separate limit on apps, your role, your
agents' grants and the CPU, memory and storage limits are what they were.
`rapadura limits` shows the base, what you earned and what is waiting.

Taking a site offline keeps its files and its quota slot, and its bytes keep
counting against your storage. The administrator must permanently purge it
before that slot and those bytes become available again.

The server is shared, so publishing is paced too: one publish or rollback
at a time per site (a second one is refused with `publish_in_progress`, try
again when the first is done), and a couple of uploads unpacked at the same
time server-wide; the rest wait their turn rather than fail.

## Security and access

- Nobody gets SSH, a panel or a server password. Only the CLI.
- Login is through GitHub, by invitation. Each machine gets its own token,
  stored in `~/.config/rapadura/credentials.json` with `0600` permissions.
- Once linked, an account is identified by its numeric GitHub ID. Claiming
  another person's former username does not give access to their account.
- Tokens expire after 90 days and can be revoked at any time
  (`rapadura logout` revokes the current machine's).
- You see and change only your own sites. The administrator sees all.
- The audit log records who performed each action, what they did, the site, and the time.
- **Never** paste your token into chat, a commit, an issue or a log. If it
  leaked, revoke it.

## Versions and rollback

Each publish is an immutable version, numbered from 1. The switch between
versions is atomic: either the whole site changes or nothing does. Before
reporting success the gateway validates the configuration, reloads the
server and checks that the new version is really being served. If any step
fails, the previous version stays live and the error comes back to you.

Every retained version also answers at its own address,
`https://<name>--v<n>.<zone>` (shown in the receipt and in
`rapadura versions`), so you can compare versions or show one that is no
longer live.
