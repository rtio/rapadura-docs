# Public profile and Explore

Every invited member can show their work in two public places, and both are
off until you turn them on:

- **Your public profile** at `https://<handle>.rapadura.net`: your display
  name, a short bio and the published projects you choose.
- **Explore** at <https://rapadura.net/explore>: the community's gallery of
  projects whose owners opted them in, searchable by title and description.

Neither one changes who can open a site. A site you publish is public at its
own address whether or not it is on your profile or in Explore; leaving it
off them only keeps it out of those lists. Turning a profile off or taking a
project out of Explore never deletes or unpublishes anything.

You manage both on the **Public profile** page of your account,
<https://agents.rapadura.net/me/profile>, or with `rapadura profile` and
`rapadura listing` in the terminal. Your agent can run the same commands for
you; every change needs the current revision, so an agent reads before it
writes.

These commands work with your own sign-in (`rapadura login`). An agent with
a token of its own (`rapadura agent create`) needs the actions for them in
its grant: `profile.read` and `profile.write` for the profile, and
`listing.read` and `listing.write` held on the exact hosts you name, never
`*`. For example:

```sh
rapadura agent create --name profile-helper --actions profile.read,profile.write
rapadura agent create --name explore-helper --apps meetup-sobral.rapadura.space \
  --actions listing.read,listing.write
```

```prompt
Show me my rapadura public profile and every project I could list on it with rapadura profile show. Tell me which projects are public on the profile now and which are excluded. Read only: do not change anything or reveal credentials. If access is denied or profile_disabled is returned, stop and tell me which grant I need to add or that the administrator has profiles switched off.
```

## Turn on your profile

Pick a **handle**: it becomes your address, `https://<handle>.rapadura.net`.
A handle is 1 to 63 lowercase letters, digits and single hyphens (no `--`).
**A claimed handle is permanent**: you cannot rename it later, so choose
carefully. A handle someone else holds is refused.

In the browser: open **Public profile**, check **Enable public profile**,
fill in **Profile handle**, **Display name** and **Bio**, choose the
**Project listing** mode and save.

In the terminal, read the current revision first, then claim:

```sh
rapadura profile show
rapadura profile claim maria-dev --revision 0 --display-name "Maria" \
  --bio "PHP and events in Sobral" --listing-mode selected
```

- `--revision` is the revision `profile show` printed. It is never guessed:
  if the profile changed meanwhile, the save is refused with
  `profile_revision_conflict` and the current revision; read again and retry.
- `--display-name` (up to 80 characters) is required to enable a profile.
- `--bio` is plain text, up to 280 characters, and may be empty (`--bio ""`).
- `--listing-mode` is `selected` or `all` (see below).

`rapadura profile show` prints your profile address, whether it is enabled,
its revision, name, bio, listing mode and one line per project you own:
host, selection, public title and description.

```prompt
Turn on my rapadura public profile with the handle maria-dev, display name "Maria", and bio "PHP and events in Sobral", listing only the projects I select. Read rapadura profile show first and use its revision. Do not switch to all mode, list projects I did not select, or reveal credentials. Before you claim the handle, remind me that it is permanent and wait for my confirmation. If the handle is unavailable, a profile_revision_conflict or grant_denied error occurs, or profile_disabled is returned, stop and tell me what I need to choose, grant, or ask the administrator. When confirmed and done, verify with rapadura profile show and give me the profile address.
```

## Choose which projects appear

Only projects that are published, not deleted and not suspended can appear.
Two listing modes decide the rest:

- **`selected`** (recommended): a project appears only after you select it.
  New projects stay off your profile until you choose them.
- **`all`**: every eligible project appears, the current ones and every
  future one, except those you excluded. Because it includes future
  projects, every write in `all` mode needs the explicit confirmation
  `--all-projects-confirmed` (in the browser, the checkbox **I agree to list
  all eligible current and future projects**).

Select or exclude one project by its full host, with the plain-text title
(up to 120 characters) and description (up to 280) shown on the profile:

```sh
rapadura profile site set meetup-sobral.rapadura.space --revision 3 \
  --listed=true --title "Meetup Sobral 2026" --description "Our first meetup, in March"
rapadura profile site set old-test.rapadura.space --revision 4 \
  --listed=false --title "" --description ""
```

`--listed=false` is an exclusion that holds in both modes. Selections are
kept when you switch modes. An empty title shows the host instead.

To change the name, bio or mode later, or to turn the profile off without
losing the handle, use `profile set`. It replaces every setting, so pass them
all:

```sh
rapadura profile set --revision 5 --handle maria-dev --enabled=true \
  --display-name "Maria" --bio "PHP and events in Sobral" --listing-mode selected
rapadura profile set --revision 6 --handle maria-dev --enabled=false \
  --display-name "Maria" --bio "" --listing-mode selected
```

`--enabled=false` hides the profile and keeps your handle and selections.
`--handle` must be the handle you already claimed (an empty one only before
you claim; a different one is refused as `profile_handle_immutable`).

## Choose how your profile looks

In the browser, open **Public profile** and expand **Appearance of your
public profile**. Three things are yours to choose:

- **Accent colours**: the two colours behind your name and round your
  initials. **From your handle** keeps the pair your handle gives; the list
  has twelve named pairs to pick from instead.
- **Show my GitHub picture**: off until you check it. When it is on, the
  picture of your GitHub account is copied to the service and shown beside
  your name in place of your initials. It appears about a minute after you
  save, and follows a change of picture on GitHub within a week. Uncheck it
  and save, and the picture is gone from your page and from the service at
  once. Your page still never names your GitHub login, but anyone who knows
  the picture can tell which account is yours.
- **Links**: up to five, each a label of up to 40 characters and an
  `https://` address. They are shown under your bio in the order you give
  them.

**Save appearance** saves them together. How the project cards move is not a
choice: under a mouse a card leans towards the pointer, and the pointer leaves
a trail of type characters on it that fades, as it does behind your name.
Visitors on a phone, or who ask their system for reduced motion, see the cards
without either. The appearance is saved apart from the
rest of the profile, so it neither needs nor changes the profile's revision.
If the appearance was changed somewhere else since you opened it, the save
is refused; reload it and make your change again. The terminal has no
command for the appearance yet.

## Give a project a cover of its own

A project's card shows a cover. For a static site you can choose the
picture: name it in the `<head>` of the site's first page (`index.html`)
and publish.

```html
<meta property="og:image" content="/cover.png">
```

- The picture is one of the site's own files, a PNG or a JPEG of up to
  4 MB, at least 200 by 125 pixels and at most 4096 on a side. A picture on
  another site is not used.
- Use 1200 by 750 pixels or another picture of the same shape (16:10). A
  picture of another shape is cut to that shape from its centre.
- The card shows a copy the service draws from your file, at most 960 by
  600 pixels. Nothing but the picture's pixels is kept: a camera's position
  or other data stored in the file is not in the copy.
- The cover appears within about a minute of the publish, and is drawn
  again each time you publish. It is the same picture a chat or a social
  network shows when someone shares your site's address.

For a static site that names no picture, and for every app, the service takes
a picture of the project's public first page in an isolated browser and keeps a
copy at the same 960 by 600 size. `og:image` always comes first: if a static
site names one of its own files, no screenshot is taken. A captured cover is
taken anonymously (with no sign-in or cookies), follows no redirect to another
host, is refreshed on publish and weekly thereafter, and falls back to the
generated cover whenever a page cannot be rendered or does not answer with an
HTML page (for example, an API root or a `401`/`403` login challenge; a
project's own HTML sign-in page on the same host is captured as its front
page).

```prompt
Give my rapadura site meetup-sobral.rapadura.space a cover for my public profile. Make or pick a 1200 by 750 PNG or JPEG inside the site's files and reference it in index.html with <meta property="og:image" content="/cover.png"> (using the real path). Do not change other pages, profile settings, or other sites. Show me the image and the diff and wait for my confirmation before publishing. If access is denied, a file is refused, or publishing fails, stop and tell me what needs fixing or granting. After I confirm, publish with a request key, follow the operation, and report the confirmed live URL and version from the receipt.
```

## Opt a project into Explore

Explore lists a project only when all of these hold:

1. your public profile is enabled;
2. the project appears on that profile (selected, or included in `all`
   mode);
3. you opted the project into Explore yourself.

Publishing a site or selecting it on your profile does **not** put it in
Explore.

On **Public profile**, find your project's address after **Explore listing for**
and expand that section. The heading above the fields repeats the address
so you can tell projects apart. Tick the **Discover** checkbox, enter a title
(up to 120 characters) and a description (up to 280), then choose
**Save Explore listing**.

The editor tells you when it's saving your changes and when it's reading
the saved listing. If it can't confirm the save, **copy your draft** and
note whether you ticked **Discover** before choosing **Reload saved listing**.
Reloading replaces your draft with the saved version without submitting it
again. Check what was saved and reapply only the changes that are missing.

In the terminal, use the revision from `listing show` (`0` in this example).

```sh
rapadura listing show meetup-sobral.rapadura.space
rapadura listing set meetup-sobral.rapadura.space --revision 0 \
  --discoverable=true --title "Meetup Sobral 2026" \
  --description "Talks, workshops and coffee for PHP people in Sobral"
```

`listing show` prints the host, revision, whether it is discoverable,
whether the administrator hid it, and the saved title and description.
`listing set` needs all four flags; `--discoverable=false` takes the project
out of Explore and keeps the saved copy. The administrator can hide a
listing that breaks the [rules](rules.md); a hidden project stays reachable
at its own address.

```prompt
Put my site meetup-sobral.rapadura.space in rapadura Explore with the title "Meetup Sobral 2026" and a one-line description you propose from the site's content. First check with rapadura profile show and rapadura listing show that my profile is enabled and the site appears on it; do not change my profile or any other site. If the profile is off, the site is not listed on it, access is denied, or an administrator hid the listing, stop and tell me what is missing and who needs to act. Show me the proposed title and description and wait for my confirmation before running rapadura listing set with the current revision. Afterward, confirm the saved listing with rapadura listing show.
```

## Find projects in Explore

On [Explore](https://rapadura.net/explore), enter part of a title or
description in **Search projects**. Use **Project kind** to show only
**Static sites** or **Apps**.

The count shows how many projects you've loaded so far. If the message
beside it says more are available, choose **More projects** to load the
next group.

To start over, choose **Clear filters** in the search form, even if nothing
matched. This clears the search, resets **Project kind** to **All projects**
and returns focus to **Search projects**.

## Like a project

When you’re signed in, select the heart on a project in Explore or on a
public profile to like it without leaving the page. Select the heart again
in either place to remove your like.

If you’re signed out, select the heart, sign in and check the project
address. Choose **Like project** or **Remove like** to confirm.

Each member account can like a project once. Both pages show the same
public count. They don’t list who liked the project. Likes don’t change
the order of projects.

## What is public

Visitors see your handle, display name and each listed project's address,
title, description, type and like count. Your profile also shows your bio,
the links and colours you chose and your GitHub picture if you asked for
it. Your GitHub login, email, other projects and unsaved
drafts are never shown. Everything is plain text:
markup in a bio or description is shown as typed, not rendered.

A project's card says **New** for two weeks after the project was made, and
**Updated** for two weeks after you publish it again. For that the page is
told two days for each listed project, the day it was made and the day of
the version it serves now, in UTC: the day, never the hour.

Your profile shows each project as a card with a cover. If a static site names
a picture of its own (see "Give a project a cover of its own"), the cover is
that picture; otherwise, for static sites without one and for apps, the cover
is a picture of the project's public first page taken by an isolated capture
service and kept by rapadura. When neither is available, the cover is drawn
from the project's address (its colours and pattern, with the initials of its
title), the same for every visitor. In every case the profile page serves the
cover from its own host and loads nothing from your site. The first project has the large card in the project list. Visitors can copy your profile's address from the page.

If the service answers `profile_disabled`, public profiles are switched off
on this server for now; ask the administrator.

## The spotlight

A profile opens with a spotlight: one of the maker’s first four projects,
with its cover across the page and its name over it. **Open site** visits
the project.

The pictures under it are the other projects in the spotlight. Select one
to show it instead. On a phone the cover is shown whole with the name under
it, and the pictures sit in one row.

The spotlight follows the order of the project list. Nothing is saved when a
visitor changes which project it shows.

Earlier, a visitor could arrange an exhibition on a **Curator’s wall** and
share an **Exhibition link**. That is gone: an address that ends in `#wall=`
now opens the profile as it is.
