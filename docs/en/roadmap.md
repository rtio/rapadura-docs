# What's next

Every invited member publishes static hotsites on `rapadura.space`, starts
from the [recipe gallery](/docs/en/recipes.html), and can opt into a
[public profile and Explore](profiles.md). Organization staff and organizers
also operate container apps and the community Laravel site (documented in
[/docs/staff/](/docs/staff/)). This page records shipped changes and features
that are still planned. An agent that tries an unavailable feature gets
`not_found`, `forbidden` or `invalid_request`.

## Shipped in v0.25.0: public-member launch on `rapadura.space`

- **Three-tier community model (`member`, `staff`/organizer, `owner`):**
  invited members publish static hotsites under `*.rapadura.space` (5 retained
  sites, 500 MB storage, 100 MB archive, `+1` first-publish bonus slot, up to
  `+3` invite bonus slots), while organization staff/organizers get a 10-site
  allowance, container apps on the Kubernetes tenants runtime and community
  Laravel site access.
- **Slim member CLI (`rapadura`) vs. operator binary (`rapadurad`):** the
  binary distributed via `/install.sh` and `/dl/` contains only the member CLI
  and local MCP server, with zero server or operator code.
- **Public profiles, Explore and starter recipes:** opt-in profiles at
  `https://<handle>.rapadura.net`, discovery at
  [rapadura.net/explore](https://rapadura.net/explore), and 57 starter
  recipes in the [gallery](/docs/en/recipes.html).
- **Kubernetes-only production:** the gateway, community site and tenants
  runtime all run on the Talos Kubernetes cluster.

## Shipped earlier

- **Custom domains for static hotsites** (`rapadura domain add`, with owner
  approval) and automatic HTTPS certificates. See [Rules and limits](rules.md#names).
- **Personal page (`/me`)**: your sites, machines and agents holding tokens,
  recent activity and refusals, and open requests. See
  [Getting started](getting-started.md#your-page).
- **Hosted MCP with OAuth 2.1**: connect claude.ai, Claude Desktop and Claude
  Code without pasting tokens. See
  [Connecting your agent](agents-setup.md#3-hosted-mcp-nothing-to-install).
- **Container apps and community Laravel site (staff/organizers)**: PHP 8.4,
  Laravel and Node 22 apps on the Kubernetes tenants runtime, plus
  policy-filtered `rapadura artisan` on `phpcomrapadura.org`. Signed-in staff
  can read the guides at [/docs/staff/](/docs/staff/).
- **WordPress lane removed (0.10.0)**: retired in favor of static hotsites
  and (for organizers) container apps.

## Also planned

Possible future improvements include deeper starter-recipe qualification,
optional managed contact forms and trivia rooms (currently Experimental and
off by default), and—for the staff apps lane—custom domains, a database
server and previews per version. Send ideas and requests to the
administrator.
