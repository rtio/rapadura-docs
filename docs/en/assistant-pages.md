# Static pages from an AI assistant

An approved member can use Rapadura's Pages integration to publish and find their own static pages from a supported assistant. The connector's tools and OAuth scope are limited to Pages. It does not grant access to other members' sites, the general MCP endpoint, REST, CLI, account administration, or hosting controls.

Use the platform-specific [Claude guide](claude.md) or [ChatGPT guide](chatgpt.md). This page covers what they share.

## Before publishing

New static pages start private, including those created by an assistant.
Open the page in [Sites](https://agents.rapadura.net/me/sites) and choose
**Copy private link**. Anyone with that link can view and forward it without
signing in. The same link follows updates and rollbacks. Choose **Make public**
to open the current version and future updates to everyone. Keep secrets and personal data out of your page.

You need an approved Rapadura account admitted to the configured GitHub organization. A pending invitation is not admission.

The membership checker polls every 60 seconds and accepts only a complete successful result. Evidence expires after 120 seconds; stale evidence causes access to be refused. The 120-second bound is Rapadura's use of membership evidence, not a guarantee about upstream GitHub propagation. When removal is observed, Rapadura revokes the person's Pages access while leaving published pages online. Rejoining permits a new authorization; it does not revive revoked tokens.

Each provider connection is independent. Disconnecting or revoking one client stops that connection. It does not automatically revoke another client's connection. For the same account, an eligible page published in one client can appear in the other. Each client must pass its own authorization and membership checks.

Check `publishing_options` for the available zones, reserved slugs, effective limits, and your capacity. Reserve a hostname with `reserve_page` before publishing; reservation consumes a slot but is not a live page. Use the full canonical lowercase hostname for `get_page` and `publish_page`, not a bare slug. `list_pages` defaults to 20 results and accepts up to 50; continue with its `next_cursor` as `after`. Operation history also defaults to 20 and caps at 50; continue with `next_cursor` as `before`.

## File and request limits

The current contract accepts up to 20 literal UTF-8 text files, 32,768 bytes per file, and 65,536 bytes total. Allowed extensions are `.html`, `.css`, `.js`, `.svg`, `.json`, and `.txt`; include root `index.html`. Paths must be relative POSIX paths of at most 240 UTF-8 bytes. Absolute paths, backslashes, dot segments, duplicate or case-fold-colliding names, invalid UTF-8, NUL, directory entries, and encoding fields are refused. Send literal text in `content`; the service does not decode Base64 or accept binary uploads. The MCP request body is limited to 512 KiB after JSON encoding. `publishing_options` reports effective limits. These are server limits, not proof of every client's maximum transfer size.

## A publish replaces the full file set

For each update, send every file that should exist in the new version. Omitted files are removed; this is not a partial patch. Include the current `expected_version` returned by page inspection. Use zero only when publishing to your own empty reservation. A stale version fails with a conflict rather than replacing a newer version.

Use a request key of 1–128 printable ASCII characters. Use different keys for different write attempts. Reuse a key only with identical arguments to recover the same attempt; changing content with an old key is refused.

## Read receipts accurately

- `empty`: a reserved hostname with no published version. It is not a live page.
- `live`: a page with a live published version.
- `deleted`: a deleted page; it is not included in the published-page list.
- `queued`, `running`, or other pending states: work is not yet proven complete.
- `succeeded`: the operation completed. Check its message and publication fields: a held result is not live. A successful publication record describes that attempt; use `get_page` to check the version serving now.
- `failed`: that attempt did not publish its new version. An older live version may still serve.
- `held` or `needs_attention`: requires human attention; it is not publication success.
- `unknown`: the outcome could not be confirmed. `not_found`: no operation is available to this connection for that selector, including an expired record. Neither proves that an uncertain request never reached the service.

A page may still report an older live version when the latest update failed or remains pending. Do not describe a held, unknown, or failed receipt as a newly live version.

## Cards in the chat

In clients that show apps inside the chat (ChatGPT, and Claude on the web and desktop), some answers come with a card beside them. Clients that don't show apps, such as Claude Code, get the same text as before.

- **Publish card.** Checking a publish's status shows the page, the operation and its state. The card checks again by itself until the version is live, failed or held, for up to 60 checks. If it stops before the end, **Check again** asks once more.
- **Page card.** Showing a page, or publishing one, shows its title, its address and what is live now ("Version 3 is live." or "Reserved. Nothing is published yet."). After a publish, the card follows it like the publish card and then shows the new version. A held publish leaves the earlier version live, and the card says both.
- **Pages and slots.** Listing your pages shows each one with its state and version; **More pages** loads the next batch. Asking for your publishing options shows how many site slots you use of your limit (a reservation takes a slot too), your storage, and the file limits.

A live public page gets an **Open page** (or **Open**) button, which opens it in your browser. The cards read only your own pages and operations, through the same connection and permission as the assistant. They never open or preview the published page inside the chat.

## Recovery and conflicts

Check operation status by operation ID or request key, or list your own recent operations. Final operation history is retained for seven days. Resolve uncertain outcomes through status and page inspection; do not retry automatically after the record expires. For a version conflict, inspect the latest page version, rebuild the complete file set, and submit a new attempt with that version and a fresh request key. Ask a Rapadura administrator for help with held operations.

## Disconnect and public content

Disconnecting a client removes that connection from the client; do not assume it invalidates a server-side OAuth credential. Use the currently supported Rapadura revocation control, with administrator help if needed, to invalidate a credential. Revocation of one client is separate from other client connections. Membership removal revokes Pages access when confirmed by the checker, but published pages remain online. Page deletion and account deletion controls must be verified with the administrator; do not assume disconnect makes published content private or deletes it.

## Availability and help

Rapadura isn't listed in the Claude or ChatGPT directories yet. Members connect it themselves, as the platform guides describe. Desktop and mobile apps haven't been through Rapadura's release checks.

Email [r@rapadura.net](mailto:r@rapadura.net) for access, membership or publishing problems.
