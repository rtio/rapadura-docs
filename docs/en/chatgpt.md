# Publish pages from ChatGPT

Connect ChatGPT to Rapadura to publish and find your static pages. The connection is limited to Pages. It cannot access other members' sites, apps, or the general Rapadura tools.

Rapadura isn't listed in ChatGPT's Plugins directory yet, so you add it yourself as a custom MCP server. Desktop and mobile apps haven't been through Rapadura's release checks.

## Who can connect

You need a Rapadura account and active membership of the [PHPcomRapadura GitHub organization](https://github.com/PHPcomRapadura). A pending invitation doesn't count: accept it first.

To ask for access, email [r@rapadura.net](mailto:r@rapadura.net) with your GitHub username.

## Connect

These steps are for ChatGPT on the web. Your plan or workspace policy decides whether you can add a custom MCP server.

1. Go to **Plugins**, select the plus button, then **Add custom MCP server**. Menu names change from time to time.
2. Enter a name, such as `Rapadura Pages`, and this URL: `https://agents.rapadura.net/mcp/pages`
3. Choose **OAuth**. Leave the client ID and secret empty.
4. Review the risk warning, continue, and select **Create as a plugin**. You should see seven tools.
5. Install the plugin and connect it. Sign in with GitHub and approve the `pages` permission. **Check that the GitHub account on the screen is the one you want.** If your browser is signed in to another account, ChatGPT connects to that account's pages.

Don't use Plugin Creator or Sites. Those build a new server, and Rapadura already has one.

## Use it

Start a new conversation, type **@**, pick the plugin, and ask for what you want. Without **@**, ChatGPT may think you mean its own Pages feature.

Check the plugin's approval setting. With **Always allow**, ChatGPT publishes without asking you first. Choose the option that asks, so you confirm each change.

## Publish a page

To create a page, reserve an address and then publish to it. A reservation uses one of your site slots.

New static pages start private, including those created by an assistant.
Open the page in [Sites](https://agents.rapadura.net/me/sites) and choose
**Copy private link**. Anyone with that link can view and forward it without
signing in. The same link follows updates and rollbacks. Choose **Make public**
to open the current version and future updates to everyone. Keep secrets and personal data out of your page.

- Text files only, sent as literal UTF-8: `.html`, `.css`, `.js`, `.svg`, `.json` and `.txt`. Binary files and Base64 aren't accepted.
- The set must include `index.html` at the root.
- Paths are relative, with no `.` or `..` segments and no duplicates.
- Up to 20 files, 32,768 bytes per file and 65,536 bytes in total. Ask ChatGPT to read your publishing options for the limits that apply to you, plus your zones, reserved slugs and free slots. These are Rapadura's limits. ChatGPT may have its own.

## Update a page

Publishing replaces the whole page. **Any file you leave out is removed.** ChatGPT must send the page's current version. If someone published in between, you get a `version_conflict` and nothing changes.

A new attempt needs a new request key. The same key with different content is refused.

If a response gets lost, ask ChatGPT to check the publish status. Records are kept for seven days. A `not_found` result proves nothing about whether the write happened, so check the page before you try again.

A refused request says why, for example `invalid_request: a file exceeds the 32768 byte limit.` Fix that and send a new attempt.

ChatGPT also shows cards in the chat: one that follows a publish until it is live, failed or held (for up to 60 checks; after that, **Check again** asks once more), one for a page, and one for your pages and site slots. See [cards in the chat](assistant-pages.md#cards-in-the-chat).

The [shared page guide](assistant-pages.md) has more on publishing states and recovery.

## Disconnect

Go to **Plugins**, open the plugin and disconnect it. That ends this ChatGPT connection. Your published pages stay online, and any connection you made from another client keeps working.

## Help

Email [r@rapadura.net](mailto:r@rapadura.net) for access, membership or publishing problems. Include your GitHub username and the operation ID if you have one. Never send a token.
