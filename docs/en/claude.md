# Using Rapadura with Claude

This guide describes the planned Claude connection for Rapadura's restricted Pages integration. It does not mean the connector is listed, accepted, or available in Claude's directory. Use this only when the Rapadura administrator has enabled the service and supplied its production connection details.

## Who can connect

You need a Rapadura account admitted to the configured GitHub organization. A pending invitation is not membership. Rapadura checks membership before protected requests. It polls every 60 seconds and refuses to rely on evidence more than 120 seconds old. This bounds Rapadura's use of stale evidence; it does not bound GitHub's own membership propagation time. When membership is removed, access stops after the checker observes that removal. Other independent client connections are not automatically revoked when you disconnect Claude.

## Connect

1. In Claude, add the Rapadura MCP connector using the production HTTPS endpoint ending in `/mcp/pages` supplied by your administrator.
2. Complete Rapadura OAuth consent in the browser. The connector requests the restricted `pages` scope, not the legacy general MCP or REST access.
3. Return to Claude and confirm the connection. If sign-in fails, reconnect through OAuth; do not copy a bearer token or password into a prompt or configuration file.

The directory listing and production URL are release gates. If they are not available, ask the Rapadura administrator for the supported connection instructions instead of using a draft or test endpoint.

## Publish and find pages

Claude exposes these tools: `list_pages`, `get_page`, `publishing_options`, `reserve_page`, `publish_page`, `get_publish_status`, and `list_publish_operations`. The connection is limited to pages you own and the supported static-page actions.

Pages are public at their URL. Publishing sends a complete replacement file set, not a patch. Include every file you want to keep. You must provide the current expected version when updating a live page; zero is for an owned empty reservation. Use a new 1–128 printable-ASCII request key for each distinct write attempt. Reuse that key only with identical arguments to recover the same attempt.

Only literal UTF-8 text files are supported: `.html`, `.css`, `.js`, `.svg`, `.json`, and `.txt`. The set must include root `index.html`. Paths are relative POSIX paths; absolute paths, backslashes, `.`/`..` segments, duplicates, case-fold collisions, NUL, invalid UTF-8, directory entries, and encoding fields are refused. Send literal text in `content`; the service does not decode Base64 or accept binary uploads. Current contract limits are 20 files, 32,768 UTF-8 bytes per file, and 65,536 bytes total. Check `publishing_options` for effective limits and quota before publishing. These are server contract limits, not a verified Claude client transfer maximum.

For a lost response, query `get_publish_status` by the original operation ID or request key. Final operation records are retained for seven days. Do not automatically repeat an uncertain write after its operation record expires.

## Understand results

- An `empty` page is a reservation and is not published.
- A `live` page has a published version. The URL can remain public even if you later disconnect Claude.
- A `deleted` page is not a live page and does not appear in `list_pages`.
- A successful publish operation is evidence that its version became live. A pending/running/queued operation is not success.
- A failed update may leave an earlier version live. The operation's failure and the page's current live version describe different facts.
- A held/needs-attention operation needs human attention and does not prove publication. An unknown/not-found result does not prove that a write never happened. Check the page and operation history; do not claim success or retry blindly.
- A version conflict means the page changed since the version you supplied. Read the current page and prepare a new complete file set with its current version and a new request key.

See the [shared page guide](assistant-pages.md) for common publishing states, conflict handling, and recovery details.

## Disconnect

Disconnect Rapadura from Claude's connector settings. That removes the connection from Claude; do not assume it invalidates a server-side OAuth credential. If you need that credential invalidated, ask a Rapadura administrator to use the currently supported revocation control. Revoking this connection must not revoke a separate client connection unless you request both. Disconnecting does not delete published pages or make their public URLs private. Confirm account and content deletion controls with the administrator before relying on them.

## Help

Ask your Rapadura administrator for access, membership, or publishing help. Public support contact details are a submission prerequisite and will be added only after the owner supplies an approved contact.
