# Using Rapadura with Claude

Connect Claude to Rapadura to publish and find your static pages. The connection is limited to Pages. It cannot access other members' sites, apps, or the general Rapadura tools.

Rapadura isn't listed in Claude's connector directory yet, so you add it yourself as a custom connector. Desktop and mobile apps haven't been through Rapadura's release checks.

## Who can connect

You need a Rapadura account and active membership of the [PHPcomRapadura GitHub organization](https://github.com/PHPcomRapadura). A pending invitation doesn't count: accept it first.

To ask for access, email [r@rapadura.net](mailto:r@rapadura.net) with your GitHub username.

Rapadura checks membership about once a minute and refuses to rely on a result older than two minutes. If you leave the organization, your connection is revoked once that check sees it. Rejoining doesn't bring the old connection back: connect again.

## Connect

1. In Claude, open the connector settings and add a custom connector. Menu names change from time to time.
2. Use this URL: `https://agents.rapadura.net/mcp/pages`
3. Sign in with GitHub and approve the `pages` permission. **Check that the GitHub account on the screen is the one you want.** If your browser is signed in to another account, Claude connects to that account's pages.
4. Back in Claude, ask it to show your published pages.

Never paste a token or password into a prompt. If sign-in stops working, reconnect.

## What Claude can do

Claude has these tools: `list_pages`, `get_page`, `publishing_options`, `reserve_page`, `publish_page`, `get_publish_status` and `list_publish_operations`. They only see pages you own.

To create a page, reserve an address and then publish to it. A reservation uses one of your site slots.

New static pages start private, including those created by an assistant.
Open the page in [Sites](https://agents.rapadura.net/me/sites) and choose
**Copy private link**. Anyone with that link can view and forward it without
signing in. The same link follows updates and rollbacks. Choose **Make public**
to open the current version and future updates to everyone. Keep secrets and personal data out of your page.

## Files and limits

- Text files only, sent as literal UTF-8: `.html`, `.css`, `.js`, `.svg`, `.json` and `.txt`. Binary files and Base64 aren't accepted.
- The set must include `index.html` at the root.
- Paths are relative, with no `.` or `..` segments, no backslashes and no duplicates.
- Up to 20 files, 32,768 bytes per file and 65,536 bytes in total. `publishing_options` shows the limits that apply to you, plus your zones, reserved slugs and free slots. These are Rapadura's limits. Claude may have its own.

## Update a page

Publishing replaces the whole page. **Any file you leave out is removed.** Claude must send the page's current version as `expected_version`, or zero for an empty reservation. If someone published in between, you get a `version_conflict` and nothing changes. Read the page again and send a new attempt.

Each write has a request key of 1–128 printable ASCII characters. A new attempt needs a new key. The same key with different content is refused.

## Read the result

| What you see | What it means |
|---|---|
| `empty` | Reserved, nothing published. |
| `live` | Published. `get_page` shows the version serving now. |
| `succeeded` | The operation finished. Read its message: a held version isn't live. |
| `queued`, `running` | Not finished yet. |
| `failed` | That attempt published nothing new. An earlier version may still be live. |
| `held`, `needs_attention` | A person has to look at it. It isn't published. |
| `not_found`, unknown | Proves nothing about whether the write happened. Check the page and its history before you try again. |

If a response gets lost, ask Claude to check the status by operation ID or request key. Records are kept for seven days. After that, don't repeat an uncertain write automatically.

A refused request says why, for example `invalid_request: a file exceeds the 32768 byte limit.` Fix that and send a new attempt.

On the web and desktop, Claude also shows cards in the chat: one that follows a publish until it is live, failed or held (for up to 60 checks; after that, **Check again** asks once more), one for a page, and one for your pages and site slots. See [cards in the chat](assistant-pages.md#cards-in-the-chat).

The [shared page guide](assistant-pages.md) has more on publishing states and recovery.

## Disconnect

Remove Rapadura in Claude's connector settings. Your published pages stay online, and any connection you made from another client keeps working.

Don't assume that removing the connector cancels its credential on Rapadura's side. If you need that, email [r@rapadura.net](mailto:r@rapadura.net).

## Help

Email [r@rapadura.net](mailto:r@rapadura.net) for access, membership or publishing problems. Include your GitHub username and the operation ID if you have one. Never send a token.
