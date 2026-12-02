## rapadura

Publish and manage sites and apps on rapadura.space

### Synopsis

rapadura publishes static sites to live URLs on rapadura.space and manages
them and your apps: versions, rollback, logs. It is built for people and
their AI agents alike: every command has --json output, errors carry stable
codes, and 'rapadura mcp' exposes the same operations to any MCP client.

Start with:  rapadura login
Then:        rapadura publish ./site --site meetup-sobral --create

### Options

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
  -h, --help                 help for rapadura
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura agent](rapadura_agent.md)	 - Give an agent a token of its own, with the apps and actions it may use
* [rapadura approvals](rapadura_approvals.md)	 - List approval requests (owner: everyone's; otherwise yours and your agents' code) and decide them
* [rapadura domain](rapadura_domain.md)	 - Custom domains for static hotsites: request one (owner approves), list, remove
* [rapadura invite](rapadura_invite.md)	 - Invite someone to Rapadura; you earn a project slot when they join
* [rapadura limits](rapadura_limits.md)	 - Show your limits, what you use of them and what is reserved (0 is no limit)
* [rapadura listing](rapadura_listing.md)	 - Manage explicit project discovery
* [rapadura login](rapadura_login.md)	 - Sign in with GitHub (device flow) and store a token for this machine
* [rapadura logout](rapadura_logout.md)	 - Revoke this machine's token and forget it
* [rapadura logs](rapadura_logs.md)	 - Show recent access-log lines for a hotsite
* [rapadura mcp](rapadura_mcp.md)	 - Run an MCP server over stdio for local agents (Claude Code, Cursor, Codex)
* [rapadura ops](rapadura_ops.md)	 - Follow the changes you made: show, list, cancel, wait
* [rapadura plan](rapadura_plan.md)	 - Show what a change would be, and whether it waits for a person, before you make it
* [rapadura profile](rapadura_profile.md)	 - Manage your own opt-in public profile
* [rapadura publish](rapadura_publish.md)	 - Publish a directory as a new live version of a hotsite or an app
* [rapadura recipe](rapadura_recipe.md)	 - Check and manage the recipe services: contact forms and trivia rooms
* [rapadura rollback](rapadura_rollback.md)	 - Make an earlier version live again
* [rapadura sites](rapadura_sites.md)	 - List, create, inspect, delete and restore hotsites
* [rapadura source](rapadura_source.md)	 - Publish a GitHub repository commit you connected in the browser
* [rapadura telemetry](rapadura_telemetry.md)	 - Inspect or toggle optional anonymous CLI telemetry (off by default)
* [rapadura update](rapadura_update.md)	 - Check for a newer rapadura CLI and install it
* [rapadura versions](rapadura_versions.md)	 - List published versions of a hotsite
* [rapadura whoami](rapadura_whoami.md)	 - Show the signed-in user and token; --full adds your sites, machines and agents, actions and requests
* [rapadura zones](rapadura_zones.md)	 - Show the domains hotsites can live under, reserved slugs and limits

