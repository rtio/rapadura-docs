# Publish pages from ChatGPT

Rapadura lets approved members publish static pages from ChatGPT. The connection does not approve membership. If you need access, follow Rapadura's membership access-request process and wait for approval before connecting. A request or pending invitation does not grant access.

## Connect

Install or open Rapadura from the ChatGPT directory and approve the requested `pages` permission. ChatGPT uses Rapadura's OAuth sign-in and may ask you to reconnect if your access expires or is revoked. A pending invitation is not active access.

## Publish a page

Ask ChatGPT to publish your page on Rapadura. A page is a static site with a root `index.html`. The initial service contract allows HTML, CSS, JavaScript, SVG, JSON, and text files. Send literal UTF-8 file content. Binary uploads and encoding fields are unsupported. The service rejects unsafe paths, duplicate paths, and unsupported files. It does not decode text that resembles Base64.

The proposed service limits are 20 files, 32,768 UTF-8 bytes per file, and 65,536 bytes total. These are not yet verified against ChatGPT's actual transfer limits. Check the integration's `publishing_options` tool before preparing content; its values are the effective service limits. Public publication means anyone with the page URL can view the published page.

Updating a page replaces the complete file set for that version. ChatGPT must read the current version before replacing it. Do not retry a request with a changed payload using the same request key. If the response is lost, repeat the exact request with the same key or ask ChatGPT to check the publish status. Operation history is retained for seven days; after that, an unknown or expired result is not permission to repeat an uncertain publish automatically.

## Find pages and disconnect

Ask ChatGPT to show your published pages or check your last publish. The list includes only eligible pages for the connected member. Disconnecting Rapadura revokes that integration connection; it does not delete pages already published.

For shared requirements and troubleshooting, see [assistant page publishing](assistant-pages.md).

## Availability

This page documents planned integration behavior. It does not mean the ChatGPT listing has been reviewed, approved, verified, or published. Limits and desktop/mobile behavior still require real-client release evidence.

The direct public access-request URL has not been supplied or verified. Add the approved link before publishing this help page.
