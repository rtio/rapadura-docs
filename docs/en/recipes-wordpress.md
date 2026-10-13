# Recipes: WordPress

Build an event site with content, a menu, a footer, an icon and images.
Page examples use the restricted gateway policy; appearance and exports
use wp-admin, and new accounts require trusted administration. Output is
illustrative: use the IDs and login from your own receipt.

How it works, in one line: `rapadura wp <site> -- <wp-cli command>`.
Everything after `--` goes to `wp-cli`, already pinned to your site and your
user. What is allowed is in [WordPress sites](wordpress.md#what-is-allowed).

## 1. Create the site

```sh
rapadura wp create php-sobral-2026 --blueprint event --title "PHP Sobral 2026" --email you@example.com
```

```text
PHP Sobral 2026 is live at https://php-sobral-2026.rapadura.net (WordPress, blueprint event).
site: https://php-sobral-2026.rapadura.net
  wp-admin: https://php-sobral-2026.rapadura.net/wp-admin/
  REST: https://php-sobral-2026.rapadura.net/wp-json/wp/v2/
  WordPress login: yourlogin
  application password (shown once): xxxx xxxx xxxx xxxx xxxx xxxx
  note: Shown once. It signs your agent in to the WordPress REST API as you (HTTP basic auth). Application passwords belong to your WordPress account, not to one site: it works on every site of the network where you have a role, and has no permissions anywhere else. Keep it like a token; revoke it in wp-admin › Users › Profile if it leaks.
  next: Edit content with wp-cli: rapadura wp php-sobral-2026.rapadura.net -- post list --post_type=page
  next: Or use the REST API at https://php-sobral-2026.rapadura.net/wp-json/wp/v2/ with HTTP basic auth: yourlogin and the application password.
  next: To log into https://php-sobral-2026.rapadura.net/wp-admin/ in a browser, set a password with: rapadura wp password php-sobral-2026.rapadura.net
```

Keep the **application password**: it is shown once and it is what gives
access to the REST API (step 8). Lost it? `rapadura wp credentials
php-sobral-2026` mints another. `--email` is only needed the first time.

Blueprints: `blank` (empty), `event` (home, schedule, speakers, venue,
registration), `meetup` (next meetup, past editions, give a talk) and
`course` (about, syllabus, enroll). `rapadura wp blueprints` lists them. The
blueprint pages are in Portuguese, with placeholder text.

```prompt
Create a WordPress site on rapadura called php-sobral-2026 with the event blueprint and the title "PHP Sobral 2026". Keep the application password in this session only, never in a file, and tell me the address and the wp-admin link.
```

## 2. See what came with it

```sh
rapadura wp php-sobral-2026 -- post list --post_type=page --fields=ID,post_title,post_name
```

```text
ID	post_title	post_name
6	Local	local
7	Inscrições	inscricoes
5	Palestrantes	palestrantes
4	Programação	programacao
3	Início	inicio
```

The blueprint pages come with placeholder text. The blueprint has also set
up the top menu (step 5) and the footer (step 6), and deleted the "Sample
Page" and "Hello world!" post WordPress puts on every new site.

The `blank` blueprint keeps WordPress's initial content. Delete those
samples through Posts and Pages in wp-admin; the gateway refuses
`post delete`.

## 3. Replace a page's content with your own file

Write the content on your computer. With block markup
(`<!-- wp:... -->`) the editor opens each part as an editable block; plain
HTML works too, as a "Classic" block.

```html
<!-- programacao.html -->
<!-- wp:heading -->
<h2 class="wp-block-heading">Saturday, November 14</h2>
<!-- /wp:heading -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody>
<tr><td>09:00</td><td>Check-in</td></tr>
<tr><td>09:30</td><td>Opening</td></tr>
<tr><td>10:00</td><td>PHP 8.5 in practice</td></tr>
</tbody></table></figure>
<!-- /wp:table -->
```

```sh
ID=$(rapadura wp php-sobral-2026 -- post list --post_type=page --fields=ID,post_name --format=json | jq -r '.[] | select(.post_name == "programacao") | .ID')
rapadura wp php-sobral-2026 -- post update "$ID" --post_content="$(cat programacao.html)"
```

```text
Success: Updated post 4.
```

The content travels **inside the command**, hence the `$(cat ...)`. Passing
the file name (`post update 4 programacao.html`) does not work: `wp-cli` runs
on the server and would look for the file there, and rapadura refuses it.
For very large pages (above roughly 100 KB), use the REST API (step 9).

## 4. Create a new page

```sh
rapadura wp php-sobral-2026 -- post create --post_type=page --post_status=publish \
  --post_title="Sponsors" --post_name=sponsors \
  --post_content="<!-- wp:paragraph --><p>Want to support us? Write to contato@phpcomrapadura.org.</p><!-- /wp:paragraph -->" \
  --porcelain
```

```text
11
```

`--porcelain` prints only the new page's ID, handy for scripts and agents.

## 5. Top menu

The network uses Twenty Twenty-Five, a block theme. The blueprint already
creates "Menu principal" navigation with page links. Open WordPress's Site
Editor in wp-admin to change items, order or labels in its navigation
block. On a `blank` site, create the navigation there.

The gateway permits ordinary posts and pages only: generic commands
cannot list, create or update `wp_navigation` posts.

## 6. Footer

The blueprint creates a footer template part with the site title. Use
WordPress's Site Editor in wp-admin to edit its text or restore the theme
footer. On a `blank` site, customize its footer in that editor.

The gateway refuses template-part posts, term changes and cache commands.
Initial blueprint setup runs through trusted server provisioning.

## 7. Title, tagline and icon

```sh
rapadura wp php-sobral-2026 -- option update blogname "PHP Sobral 2026"
rapadura wp php-sobral-2026 -- option update blogdescription "The PHP meetup of the Ceará backlands"
```

Set the site icon in wp-admin. Upload local images through the REST API
(next step); the gateway refuses media import and `site_icon` changes.

## 8. Images from your computer (REST API)

With the login and the application password from step 1:

```sh
export WP_SITE=https://php-sobral-2026.rapadura.net
export WP_AUTH="yourlogin:xxxx xxxx xxxx xxxx xxxx xxxx"

curl -s -u "$WP_AUTH" \
  -H "Content-Disposition: attachment; filename=palco.png" \
  -H "Content-Type: image/png" \
  --data-binary @palco.png \
  "$WP_SITE/wp-json/wp/v2/media" | jq '{id, source_url}'
```

```text
{
  "id": 15,
  "source_url": "https://php-sobral-2026.rapadura.net/wp-content/uploads/sites/7/2026/10/palco.png"
}
```

To put the image on a page, use `source_url` in an image block:

```html
<!-- wp:image --><figure class="wp-block-image"><img src="https://php-sobral-2026.rapadura.net/wp-content/uploads/sites/7/2026/10/palco.png" alt="The PHP Sobral stage"/></figure><!-- /wp:image -->
```

Upload space per site is 100 MB.

## 9. Pages through the REST API

The same application password creates and edits pages. Good for agents that
prefer HTTP, and for large content.

```sh
# list
curl -s -u "$WP_AUTH" "$WP_SITE/wp-json/wp/v2/pages?per_page=50&_fields=id,slug,title"

# create
curl -s -u "$WP_AUTH" -H "Content-Type: application/json" \
  -d '{"title":"Code of conduct","slug":"conduct","status":"publish","content":"<!-- wp:paragraph --><p>Respect above all.</p><!-- /wp:paragraph -->"}' \
  "$WP_SITE/wp-json/wp/v2/pages" | jq '{id, link}'
```

```text
{
  "id": 16,
  "link": "https://php-sobral-2026.rapadura.net/conduct/"
}
```

```sh
# update page 16
curl -s -u "$WP_AUTH" -H "Content-Type: application/json" \
  -d '{"status":"draft"}' "$WP_SITE/wp-json/wp/v2/pages/16" | jq '{id, status}'
```

The password belongs to your WordPress account, not to this one site: it
works on every site of the network where you have a role (your own sites)
and has no permissions anywhere else. The full reference is the
[WordPress REST API](https://developer.wordpress.org/rest-api/reference/).

## 10. Bring in a co-organizer

Ask the network administrator to prepare the person's verified account
and assign the appropriate site role: `editor` for content, `author` for
their own posts, or `administrator` for subsite administration.

The gateway refuses all user-management commands. A Rapadura invitation
does not transfer site ownership or automatically grant WordPress access.
Do not share your application password: it grants access to every site
assigned to your account.

## 11. Draft, unpublish, delete

```sh
rapadura wp php-sobral-2026 -- post update 16 --post_status=draft
```

This keeps the page offline. To trash or permanently delete content, use
Posts or Pages in wp-admin; the gateway refuses `post delete`.

## 12. Back up the content

Use **Tools › Export** in wp-admin to download a WXR file. It contains
posts, pages and image references; retain the image files separately if
you need a complete backup.

To restore content on another site, use **Tools › Import** in wp-admin.
Ask the network administrator to enable the importer if it is unavailable.
The gateway refuses exports and plugin changes.

## 13. Replace a string across the site

List pages with `post list --post_type=page --format=json`, read content
with `post get <id> --field=post_content`, and update selected pages with
`post update <id> --post_content=...`. Review replacements before publishing.
For database-wide changes, ask the server administrator; the gateway
refuses `search-replace`.

## 14. For agents: JSON output

With `--json` before the `--`, the answer separates output, errors and exit
status:

```sh
rapadura --json wp php-sobral-2026 -- option get blogname
```

```text
{
  "host": "php-sobral-2026.rapadura.net",
  "args": [
    "option",
    "get",
    "blogname"
  ],
  "stdout": "PHP Sobral 2026\n",
  "stderr": "",
  "exit_code": 0,
  "duration": "1.2s"
}
```

Over MCP, the `wp_cli` tool takes the same arguments as a list:
`["option", "get", "blogname"]`.

## What you cannot do, and what to do instead

| I want to | what happens | do this |
|---|---|---|
| install a plugin or theme | refused | ask the administrator; today only Twenty Twenty-Five is enabled |
| `media import` | refused by the gateway | REST API (step 8) |
| `post create page.html` | refused, same reason | `--post_content="$(cat page.html)"` |
| change the menu or footer | internal post types are refused by the gateway | Site Editor in wp-admin (steps 5 and 6) |
| change my password or credentials | `user update` is refused | `rapadura wp password` / `rapadura wp credentials` |
| touch another site or the network | refused | only your own site is reachable |

## Ready-made prompts

```prompt
On the php-sobral-2026 WordPress site on rapadura, replace the placeholder text of every blueprint page with real content about PHP Sobral 2026 (November 14, Sobral, Ceará). Use WordPress block markup and show me the final list of pages.
```

```prompt
On php-sobral-2026, relabel the top menu in English (Schedule, Speakers, Venue, Register), add a link to the Sponsors page, and change the footer to say "organized by the PHP Com Rapadura community". Check by opening the home page.
```

```prompt
Upload the photos in ./photos to the php-sobral-2026 media library through the REST API, using the application password I will paste, and create a "Gallery" page with all of them.
```

```prompt
Guide me through exporting php-sobral-2026 content in wp-admin and keeping its image files too.
```
