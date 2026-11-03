# Getting started

This page takes you from nothing to a published hotsite in about five
minutes. If you would rather have your agent do everything, skip to
[Connecting your agent](agents-setup.md), but install the CLI anyway: it is
what the agent uses.

## 1. Ask for an invite

Access is by invitation, but you do not have to ask for one by hand: the
first time you sign in (step 3) the administrator gets a request to approve,
and `rapadura login` answers `not_invited` until they do. Then sign in
again. The administrator can also invite you ahead of time with
`rapadura admin invite <your-username>` (see [Administration](admin.md)).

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

## 3. Sign in with GitHub

```sh
rapadura login
```

The CLI shows a code and the address `https://github.com/login/device`. Open
it, enter the code, authorize the **rapadura** app. The CLI notices by itself
and stores a token in `~/.config/rapadura/credentials.json` on macOS and
Linux, or `%AppData%\rapadura\credentials.json` on Windows (readable only by
your user). Every machine gets its own token; it lasts 90 days and can be
revoked at any time with `rapadura logout`.

Check who you are to the system:

```sh
rapadura whoami
```

### Your apps and your agent's access

Each site/app records the user who created it as its owner. `rapadura sites
list` lists what you can manage; `rapadura sites show <host>` shows its owner.
An agent-created app belongs to the person behind the agent's token.
An agent's grant restricts its person's existing access. Ordinary users
cannot grant other people's apps; the platform owner's broader access also
extends to their agent when its grant permits. With the agent's token in
use, `rapadura agent grant` shows its
apps and actions. Ask the app/platform owner when access is missing.
The community Laravel app is shared by explicitly granted members, not a
personal environment. See the [permissions matrix](agents-setup.md#ownership-and-permissions).

```prompt
List the apps this agent can manage, their owners and the allowed actions. Distinguish personal apps from shared ones. Do not change anything or reveal secret values. If a grant is missing, tell me who needs to grant it.
```

### Your page

Everything about your account is on **<https://agents.rapadura.net/me>**:
sign in with the same GitHub account and see your sites (state, version,
last publish, domains), every machine and agent that holds a token in your
name, with a **Revoke** button for each, what your agents did and what the
policy refused, and the requests you filed with what to do next. Nothing on
it is about anyone else. The same view from the CLI is
`rapadura whoami --full`; your agent gets it from the `whoami` tool.

The first time you sign in, the top of the page says **You're in**: your
role (an ordinary member manages only their own sites and apps), the limits
that bind you (sites, storage, the size of one upload, how many versions the
gateway keeps) and what to do first. `rapadura login` prints the same
summary when it finishes, and the limits stay on the page afterwards.

## 4. Publish

Have a directory with the site's public files and an `index.html` at its
root. Hand-written HTML or the output of any generator (Astro, Hugo, Vite,
Jekyll, Stattic) both work. Publish **the output directory**, never the
repository root.

```sh
rapadura publish ./dist --site meetup-sobral --create --title "Meetup Sobral 2026"
```

- `--site` names the hotsite. A bare name (`meetup-sobral`) becomes
  `meetup-sobral.rapadura.net`. For the other zone use the full name
  (`meetup-sobral.phpcomrapadura.org`) or `--zone phpcomrapadura.org`.
- `--create` creates the site if it does not exist yet.
- `--title` is only a friendly label shown in receipts.

The answer is a **receipt**: the address, the version number, how many files
went up, and next steps.

```text
Packed 12 files (0.4 MB), uploading...
Created meetup-sobral.rapadura.net
Meetup Sobral 2026 is live at https://meetup-sobral.rapadura.net (version 1).
  live: https://meetup-sobral.rapadura.net
  version: 1 (12 files, 0.4 MB)
  version url: https://meetup-sobral--v1.rapadura.net
  next: Open https://meetup-sobral.rapadura.net to confirm the result; the first HTTPS visit may take a few seconds while the certificate is issued.
  next: Publish again to the same site to update it. Roll back any time with: rapadura rollback meetup-sobral.rapadura.net 1
  next: Version 1 keeps its own address for as long as it is retained: https://meetup-sobral--v1.rapadura.net
```

The first HTTPS visit may take a few seconds while the certificate is
issued.

## 5. Update, roll back, inspect

```sh
rapadura publish ./dist --site meetup-sobral -m "footer fix"   # new version
rapadura versions meetup-sobral                                # history
rapadura rollback meetup-sobral 3                              # back to version 3
rapadura sites list                                            # your sites
rapadura sites show meetup-sobral                              # one site in detail
rapadura logs meetup-sobral -n 50                              # recent requests
```

Every version also has its own permanent address
(`meetup-sobral--v3.rapadura.net`), shown in the receipt and in `rapadura versions`.

To take a site offline:

```sh
rapadura sites delete meetup-sobral --yes
```

The files are kept for a while; as long as they exist,
`rapadura sites restore meetup-sobral` brings the site back. Deleted sites
still count toward your quota while retained; ask the owner to purge a site
to free the slot.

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
