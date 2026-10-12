# rapadura

rapadura publishes hotsites for PHP Com Rapadura to live URLs under
`rapadura.net` and `phpcomrapadura.org`, and manages them afterwards:
versions, rollback, logs. It is built for people and their AI agents alike.

- **Install:** `curl -fsSL https://agents.rapadura.net/install.sh | sh`
- **Sign in:** `rapadura login` (GitHub, invite only)
- **Publish:** `rapadura publish ./site --site meetup-sobral --create`
- **Agents:** [agents.md](agents.md) · **Errors:** [errors.md](errors.md) · **Skill:** [skill.md](skill.md) · [llms.txt](llms.txt)

## How it works

Each publish becomes an immutable version. The hostname switches to the new
version atomically after nginx validates and reloads, and the gateway checks
the new version is actually being served before it reports success. Rolling
back is one command. Deleting takes the site offline but keeps the files so
the owner can restore it.

The static lane never executes code. PHP and other server-side files are
refused at upload time, and nginx returns 404 for them even if one slipped
through. Credentials (`.env`, keys, `.ssh`) are refused as well.

## Access

Nobody gets SSH or panel access. People sign in with GitHub after the owner
invites their login. Each machine gets its own token, stored in
`~/.config/rapadura/credentials.json` with 0600 permissions. Tokens can be
listed and revoked at any time, and every action is recorded in an audit log.
Staff see and change only their own sites.
