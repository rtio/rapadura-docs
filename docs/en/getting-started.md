# Getting started

This guide helps you publish a hotsite in about five minutes. To ask your
agent to publish it, see [Connecting your agent](agents-setup.md). Install the
CLI for terminal/local use. A browser or hosted agent can use
[hosted MCP without installing it](agents-setup.md#3-hosted-mcp-nothing-to-install).

## 1. Ask for an invite

Access is by invitation. The first time you sign in (step 3), the
administrator receives an approval request. Until they approve it,
`rapadura login` returns `not_invited`. Sign in again after approval.
The administrator can also invite you in advance.

## 2. Install the CLI

**macOS and Linux**

```sh
curl -fsSL https://agents.rapadura.net/install.sh | sh
```

The installer puts the binary in `~/.local/bin/rapadura` and tells you if that
directory is not on your `PATH` yet. It verifies the exact binary against the
release's `SHA256SUMS` before replacing an existing installation. To confirm:

```sh
rapadura --version
```

### Keeping it current

```sh
rapadura update --check   # what is recommended; changes nothing
rapadura update           # download, verify and install it
```

<details markdown="1">
<summary>Update details, Windows/manual downloads, and optional CLI headers</summary>

`rapadura update` replaces only the CLI binary: your login and configuration
stay as they are, and the previous binary is kept as `rapadura.previous`. It
downloads from the release host your build was released for, over HTTPS, and
installs nothing that does not match the release's `SHA256SUMS`. A binary
managed by Homebrew, a package manager or a service is left alone and the
command says what to run instead. If it cannot update (no write permission,
no network), run the installer above again; it does the same checks. After an
update, restart any agent that runs `rapadura mcp`.

Interactive commands print a one-line notice on stderr when an update exists.
Turn it off with `rapadura update --notices=off` or `RAPADURA_NO_UPDATE_CHECK=1`.
Online requests also carry passive version/platform `User-Agent` and coarse
`Rapadura-Client-Context` headers with zero extra calls; see
[CLI request headers and privacy](rules.md#cli-request-headers-and-privacy).
Optional local/pre-flight CLI telemetry is **off by default**: inspect the
exact schema with `rapadura telemetry show`, toggle it with
`rapadura telemetry on|off|status`, or override it with `DO_NOT_TRACK=1` or
`RAPADURA_TELEMETRY=0` ([Opt-in CLI telemetry](rules.md#opt-in-cli-telemetry)).

**Manual download (including Windows).** Download the binary for your system
and `SHA256SUMS` from <https://agents.rapadura.net/dl/>. Before running it,
compare its SHA-256 digest to the exact filename entry in the manifest:

```powershell
Get-FileHash .\rapadura_windows_amd64.exe -Algorithm SHA256
```

After verifying the digest, place the executable in a directory on your PATH.

The binary and manifest come from the same host. For an independently verified
release digest, set `RAPADURA_SHA256` when running a saved copy of the installer;
it must match the selected platform's binary. This also checks the manifest
against that pin. Checksums alone do not protect against a compromised host
that serves both files (or a modified installer).

</details>

## 3. Sign in with GitHub

```sh
rapadura login
```

The CLI shows a code and the address `https://github.com/login/device`. Open
the address, enter the code, and authorize the **rapadura** app. The CLI then
stores a token that only your user can read. On macOS and Linux, the token is
in `~/.config/rapadura/credentials.json`. On Windows, it is in
`%AppData%\rapadura\credentials.json`. Each machine has its own token. The
token lasts 90 days; you can revoke it at any time with `rapadura logout`.

Check who you are to the system:

```sh
rapadura whoami
```

### Your sites and your agent's access

Each site records the user who created it as its owner. `rapadura sites list`
lists what you can manage; `rapadura sites show <host>` shows its owner.
An agent-created site belongs to the person behind the agent's token.
An agent's grant restricts its person's existing access. Ordinary members
cannot grant other people's sites to their agents. With the agent's token in
use, `rapadura agent grant` shows its sites and actions. Ask the site or
platform owner when access is missing. See the
[permissions matrix](agents-setup.md#ownership-and-permissions).

```prompt
List the sites this agent can manage, their owners and the allowed actions. Do not change anything or reveal credentials. If a grant is missing, tell me who needs to grant it.
```

### Your page

Open the [Rapadura sign-in page](https://agents.rapadura.net/auth/login), select **Continue with GitHub**, and choose the GitHub account that has your invitation. To change accounts later, select **Switch GitHub account** in the workspace sidebar. This ends your current Rapadura session. You can then choose another account or leave the browser signed out. Switching accounts on github.com alone keeps the current Rapadura session active.

Everything about your account is on **<https://agents.rapadura.net/me>**:
sign in with the same GitHub account and see your sites,
every machine and agent that holds a token in your
name, with a **Revoke** button for each, what your agents did and what the
policy refused, and the requests you filed with what to do next. Nothing on
it is about anyone else. The same view from the CLI is
`rapadura whoami --full`; your agent gets it from the `whoami` tool.

The first time you sign in, the top of the page says **You're in**: your
role (a member manages only their own static hotsites), the limits
that bind you (5 retained sites by default, 500 MB storage, 100 MB per upload,
20 retained versions, plus bonus slots) and what to do first. `rapadura login`
prints the same summary when it finishes, and the limits stay on the page
afterwards.

Check **Overview** in the workspace or run `rapadura limits` to see how
many container apps your account can have. Each app uses both an app slot
and a site slot. A `staff` account can have zero app slots and still
create static sites within its site limit. The platform owner has no limit
on either count. Check **Laravel apps** separately for shared app access.

In [Sites](https://agents.rapadura.net/me/sites), check the state, version,
last publish time, domains and, when available, the size of the live version.
When you search by title or an alternate public address, the matching
text appears even on a phone. Check it before deleting or restoring a
site. Select the original hostname to manage the site, even if its public
address has changed.

On a static site, **Public** or **Private** tells you who can view the
page once you publish it. If you see **Not yet published**, publish a
version before sharing. **Open live site** opens the public page in a new
tab and appears only for published, public sites that haven't been deleted.

**Next** and **Previous** bring the new results into view and move keyboard
focus to the first site's hostname. Screen readers announce the range of
sites shown. The address keeps your filters and page, so you can reload
the list or go back from a site's details without losing your place.
Changing the search or a filter takes you to page one. If your page no
longer exists, you see the last available page.

**Sites** warns you when you reach or exceed your site limit. You can
still publish to existing sites and restore deleted ones. To create a
new site, you need a free slot. A deleted site keeps its slot until the
Rapadura owner purges it.

## 4. Publish

Put the site's public files in a directory with an `index.html` at its root.
You can use hand-written HTML or output from a generator such as Astro, Hugo,
Vite, Jekyll, or Stattic. Publish **the output directory**, never the
repository root.

```sh
rapadura publish ./dist --site meetup-sobral --create --title "Meetup Sobral 2026"
```

- `--site` names the hotsite. A new site is created under `rapadura.space`:
  a bare name (`meetup-sobral`) becomes `meetup-sobral.rapadura.space`.
  `rapadura zones` lists the zones and limits that apply to you. A site
  created earlier under another zone keeps its address; name it in full.
- `--create` creates the site if it does not exist yet.
- `--title` sets the title you can search for in **Sites**.

The **receipt** shows the version and file count. New static sites start
**Private**. Publishing an update keeps the current audience. Existing public
sites stay public.

Open the site in [Sites](https://agents.rapadura.net/me/sites) and choose
**Copy private link**. Anyone with the full link can view the current page
without signing in and can forward it to others. Use a browser with JavaScript
and cookies enabled. Reopen the original link when your viewing session expires.
**Reset private link** ends everyone's viewing sessions and replaces the link.
People keep any copies they downloaded.

When you're ready, choose **Make public** and check the version and address.
Anyone can then open that address and see future updates. Previous links
still open the public page. Listing it in Explore is a separate choice.
**Make private** closes public access and gives the page a fresh private link.

## 5. Update, roll back, inspect

```sh
rapadura publish ./dist --site meetup-sobral -m "footer fix"   # new version
rapadura versions meetup-sobral                                # history
rapadura rollback meetup-sobral 3                              # back to version 3
rapadura sites list                                            # your sites
rapadura sites show meetup-sobral                              # one site in detail
rapadura logs meetup-sobral -n 50                              # recent requests
```

A version address such as `meetup-sobral--v1.rapadura.space` only works
while the page is public and that version was public and is still retained.

Share the same private link after an edit or rollback. It always opens the
current version. Publishing a page publicly keeps earlier private drafts
off public version addresses. To restore one of those drafts, make the page
private, roll back, review the result and choose **Make public** when ready.

To take a site offline:

```sh
rapadura sites delete meetup-sobral --yes
```

Rapadura keeps the files for a while. While the files exist, run
`rapadura sites restore meetup-sobral` to bring the site back. Deleted sites
count toward your quota while retained. Ask the owner to purge a site to free
the slot.

## 6. On another machine, or in CI

Run `rapadura login` again on the new machine. Each one gets its own token.
In CI, or for an agent that cannot open a browser, export `RAPADURA_TOKEN`
with a valid token instead of using the credentials file. Never commit a
token, paste it into chat, or write it to a log. A complete GitHub Actions
example is in [Recipes: static sites](recipes-static.md#publish-on-every-push-github-actions).
Every machine's token is listed on [your page](#your-page), where you can
revoke one you no longer use.

## Next steps

- [Recipes: static sites](recipes-static.md): plain HTML, generators, redirects, CI.
- [Connecting your agent](agents-setup.md): to ask for all of this in plain language.
- [Recipe gallery](/docs/en/recipes.html): starter recipes with a prompt to copy.
- [Public profile and Explore](profiles.md): show your sites at `<handle>.rapadura.net` and in [Explore](https://rapadura.net/explore).
