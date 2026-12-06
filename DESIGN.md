---
name: Rapadura Network documentation
description: A warm, clear, practical community field guide.
colors:
  primary: "#e8884a"
  molasses-950: "#2b1a10"
  molasses-900: "#3b2416"
  cane-100: "#f3e2c9"
  surface-page: "#fcfaf6"
  surface-raised: "#f5efe6"
  surface-code: "#f3ece2"
  text-primary: "#221a13"
  text-secondary: "#6f6357"
  border-subtle: "#d8ccbb"
  border-control: "#8c7b68"
  link: "#b5541c"
  link-strong: "#914215"
  info-text: "#245e78"
  info-surface: "#e9f1f5"
  dark-surface-page: "#171310"
  dark-surface-raised: "#1d1814"
  dark-surface-code: "#1b1613"
  dark-text-primary: "#efe7db"
  dark-text-secondary: "#a69886"
  dark-border-subtle: "#3d322a"
  dark-border-control: "#857461"
  dark-info-text: "#9dcfe5"
  dark-info-surface: "#1e2d34"
typography:
  headline: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "2rem", fontWeight: 600, lineHeight: 1.15, letterSpacing: "-0.025em"}
  title: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "1.35rem", fontWeight: 600, lineHeight: 1.25, letterSpacing: "-0.015em"}
  subtitle: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "1.0625rem", fontWeight: 600, lineHeight: 1.35}
  body: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "1rem", fontWeight: 400, lineHeight: "1.75rem"}
  lead: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "1.125rem", fontWeight: 400, lineHeight: "2rem"}
  label: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "0.95rem", fontWeight: 600, lineHeight: 1.35}
  caption: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "0.875rem", fontWeight: 400, lineHeight: "1.25rem"}
  navigation: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "0.875rem", fontWeight: 400, lineHeight: "1.5rem"}
  navigation-selected: {fontFamily: "Lexend, system-ui, -apple-system, sans-serif", fontSize: "0.875rem", fontWeight: 600, lineHeight: "1.5rem"}
  code: {fontFamily: "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace", fontSize: "0.875rem", fontWeight: 400, lineHeight: "1.5rem"}
rounded:
  action: "0.75rem"
  input: "0.5rem"
  card: "0.875rem"
  md: "0.375rem"
  lg: "0.5rem"
spacing:
  "1": "0.25rem"
  "2": "0.5rem"
  "3": "0.75rem"
  "4": "1rem"
  "5": "1.25rem"
  "6": "1.5rem"
  "8": "2rem"
  "12": "3rem"
  "16": "4rem"
  "20": "5rem"
  "22": "5.5rem"
components:
  copy-button: {backgroundColor: "{colors.surface-raised}", textColor: "{colors.text-primary}", typography: "{typography.label}", rounded: "{rounded.action}", padding: "0.65rem 1.15rem"}
  menu-button: {backgroundColor: "{colors.surface-raised}", textColor: "{colors.text-primary}", typography: "{typography.label}", rounded: "{rounded.action}", padding: "0.65rem 1.15rem"}
  language-selected: {backgroundColor: "{colors.cane-100}", textColor: "{colors.text-primary}", typography: "{typography.label}", rounded: "{rounded.action}", padding: "0.65rem 1.15rem"}
  sidebar-item: {textColor: "{colors.text-secondary}", typography: "{typography.navigation}", rounded: "{rounded.lg}", padding: "0.625rem 0.75rem"}
  sidebar-item-selected: {backgroundColor: "{colors.cane-100}", textColor: "{colors.text-primary}", typography: "{typography.navigation-selected}", rounded: "{rounded.lg}", padding: "0.625rem 0.75rem"}
  prompt-container: {backgroundColor: "{colors.surface-code}", textColor: "{colors.text-primary}", typography: "{typography.body}", rounded: "{rounded.input}"}
  code-container: {backgroundColor: "{colors.surface-code}", textColor: "{colors.text-primary}", typography: "{typography.code}", rounded: "{rounded.input}"}
  info-notice: {backgroundColor: "{colors.info-surface}", textColor: "{colors.info-text}", typography: "{typography.body}", rounded: "{rounded.card}", padding: "0.75rem 1rem"}
  inline-code: {backgroundColor: "{colors.surface-code}", textColor: "{colors.text-primary}", rounded: "{rounded.md}", padding: "0.125rem 0.375rem"}
  toc-item: {textColor: "{colors.text-secondary}", typography: "{typography.navigation}", padding: "0.5rem 0.75rem"}
  search-input: {backgroundColor: "{colors.surface-page}", textColor: "{colors.text-primary}", typography: "{typography.body}", rounded: "{rounded.input}", padding: "0.65rem 0.75rem", width: "100%"}
---

# Design System: Rapadura Network documentation

## Overview

**Creative North Star: "Community field guide"**

Warm, clear, practical. The interface pairs a paper-like reading surface with
rounded Lexend lettering, brown text, and caramel accents. Navigation supplies
structure around the article; bordered instruction panels make prompts and
commands easy to find without turning the guide into a dashboard.

Components are approachable and restrained. Depth comes from tonal layers and
fine borders. Dark mode keeps the same shapes, typography, and layout, using
warm dark surfaces and light text rather than introducing another identity.

**Key Characteristics:**

- Warm surfaces with a restrained community identity.
- One sans-serif family for reading; monospace for technical syntax.
- Flat panels, rounded controls, and explicit selection and focus states.
- The same visual grammar across languages, themes, and screen sizes.

This records the incumbent documentation theme, not a redesign. Sources are
`theme/assets/tokens.css`, `theme/assets/docs.css`, `theme/assets/docs.js`,
`theme/main.html`, and `scripts/site.py`. Representative generated pages were
inspected in light and dark themes at desktop and phone widths.

## Colors

Keep the source vocabulary of Molasses, Caramel, Cane, Sand, and Ink; use
semantic roles when applying those colors. The frontmatter contains the
values used by this documentation interface, not every shared brand token.
The sidecar's generated tonal ramps are preview aids, not additional authored
palette steps.

### Primary

- **Caramel** (`primary`, source `--rp-caramel-500`): the brand accent and skip
  action fill; also links and keyboard focus in dark mode.
- **Brown links** (`link`, `link-strong`): light-mode links and focus. Article
  and utility links retain underlines; do not use bright Caramel as the
  light-mode body-link substitute.
- **Cane and Molasses**: light selection uses Cane with Ink text; dark
  selection uses Molasses 900 with Cane text. Molasses 950 is the skip
  action's text color.

### Neutral

- **Warm paper** (`surface-page`, `surface-raised`, `surface-code`): separate
  article canvas, header/control surfaces, and instruction panels.
- **Ink** (`text-primary`, `text-secondary`): distinguish reading text from
  navigation, captions, and supporting information.
- **Fine borders** (`border-subtle`, `border-control`): separate structure
  quietly, with a stronger outline for Copy and Menu controls.
- Matching `dark-` roles provide the same functions on dark brown surfaces.
  Info notices also have paired light/dark text and surface tokens.

**The Theme Pair Rule.** Apply colors through the existing semantic CSS
variables. Frontmatter component colors describe light mode; the dark roles
and selection mapping above describe dark mode. Do not freeze a component to
its light palette. The shared stylesheet's marketing selector is not applied
by the documentation template.

## Typography

**Reading and heading font:** self-hosted Lexend with the frontmatter's system
fallbacks. **Code font:** the system monospace stack. The larger, rounded
letters carry the warmth; weight, spacing, and hierarchy supply precision.

- **Brand text & strong inline emphasis:** semibold (`600`), never bolder (`700`). Band sizes: desktop brand text `1.25rem` (`1.125rem` in compact header), dock labels `0.8125rem` (`1.4` line-height), secondary setup notes `0.9375rem`.
- **Headline:** document and index h1 (including promoted CLI reference headings); use the `headline` role, including its
  tighter tracking. The current index does not introduce a larger display size.
- **Title / subtitle:** h2 and h3. Headings use semibold weight and balanced
  wrapping; h4–h6 retain the body size with semibold emphasis.
- **Body:** articles and prose prompts. **Lead:** index introductory text.
- **Label:** controls. **Caption:** code-panel headers and utility text.
  Sidebar group labels are semibold captions; brand text is semibold at
  1.25rem on desktop and 1.125rem in the compact header.
- **Navigation:** sidebar and table-of-contents links, with semibold selected
  items. **Code:** shell commands and technical output.

**The Prompt Is Prose Rule.** Agent instructions use Lexend body typography,
even inside a preformatted panel. Shell commands and inline identifiers use
monospace. Preserve this distinction when adding examples.

## Layout

- A centered shell (86rem maximum) contains a left navigation column (15rem),
  flexible article, and right table-of-contents column (14rem). Outer desktop
  gutters are 1.5rem. The article's inner area is at most 46rem, inside a
  51rem content box including padding. Ordinary prose and lists are capped
  at 36rem; code and tables keep their own local width. Prose uses pretty
  wrapping while headings retain balanced wrapping.
- Article padding is 2rem top, 2.5rem horizontally, and 5rem bottom. Paragraph
  gaps are 1rem; h2 sections begin with 2.5rem of separation. Spacing follows
  the existing quarter-rem unit.
- The sticky header has an 80px desktop minimum. Navigation and contents
  rails scroll independently when necessary. A contents rail is rendered
  only when the template finds at least four relevant headings.
- At widths up to 75rem, contents move above the article and start collapsed
  with JavaScript. At widths up to 52rem, the layout becomes one column, the
  community tag disappears, and Menu controls navigation below the header.
  Article and contents padding becomes 1rem horizontally.
- Between 22.5rem and 52rem, the header uses a 4.5rem minimum-height model;
  narrower screens use a 7.5rem fallback. JavaScript measures actual header
  height for the navigation sheet and heading scroll offsets.
- The member index omits the side rails and centers the introduction, guide
  links, and footer on one grid. From 58rem, the introduction sits beside its
  setup prompt. On smaller screens the invitation note and guide links precede
  the prompt. The three task examples form columns from 48rem.
- On the member and staff hubs, footer (`contentinfo`) sits outside `<main>` inside the aligned layout column. On doc pages, `<nav class="toc-nav">` wraps `<details class="toc">` as a top-level landmark supporting nested `h3` headings and scroll-spy `aria-current="location"`.
- Tables sit inside `<div class="table-scroll" tabindex="0" role="region" aria-label="...">` with non-breaking inline code cells (`white-space: nowrap`) and horizontal keyboard scrolling. Code and prompt text wrap within their panels without `overflow: hidden` clipping their focus outlines.

## Elevation & Depth

Flat, with tonal layers and fine borders. Documentation panels have no diffuse
drop shadows. Sticky header and navigation ordering create functional layering
without adding a new material treatment.

**The Panel Depth Rule.** Separate reading panels with the existing surface
roles and subtle borders. Do not add floating-card shadows to those panels
as a routine refinement.

## Shapes

Use gently rounded rectangles: action corners for controls, input corners for
code and prompt panels, and card corners for information notices. The
frontmatter preserves the mixed source naming: `md` is the smaller inline-code
corner and `lg` is the sidebar-item corner; neither replaces `rounded.action`.

Structural rules and panel edges use one-pixel borders. Copy and Menu specify
a stronger border (1.5px in CSS; rasterization may snap it). Keyboard focus is
a three-pixel outline with a three-pixel offset; tables put that outline
inside their scroll box. The agent dock uses the card radius and its icon backplates use
the input radius.

## Components

### Buttons and language selection

Approachable and restrained. Controls have a minimum height and width of
2.75rem. Copy inherits secondary caption text; Menu uses primary text. Both
use the raised surface and control border. The selected language is a filled
Cane/Molasses choice with the correct theme's selection text; unselected
choices remain quiet. Compact header padding narrows without reducing height.

Focus uses the shared visible outline. The member index uses the caramel
action fill and its hover color for the setup prompt’s Copy button. Language
state is expressed with `aria-pressed` or `aria-current` as appropriate.

### Navigation

Sidebar links use rounded rows, secondary text, a raised hover surface, and a
filled semibold current item. Sidebar links and contents links have a 2.75rem
minimum height. The contents disclosure has a visible SVG chevron that turns
when expanded. The contents list uses a fine vertical rule. On phones, Menu
opens the navigation sheet; Escape closes it and returns focus to Menu.
Without JavaScript, sidebar navigation remains available in the document.

### Prompt and code panels

Bordered containers have a raised label strip, a code-toned content surface,
and one-rem content padding. Agent prompts use a figure caption and prose
text. Task prompts and the member setup prompt start collapsed in native
details. Copy stays visible in the caption. When scripting is disabled, the
member landing offers a link that reveals the prompt for manual copying. Plain technical output has no copy action.

Copy feedback temporarily changes the label and holds its width steady.
Success is announced through a live status region; failure exposes the prompt
for manual copying. Keep labels and feedback localized.

### Information, tables, and inline code

Information notices use the paired info surface/text colors, card corners,
and the frontmatter padding. Tables have subtle horizontal rules, muted
medium-weight headings, and local horizontal scrolling. Inline identifiers
use a small bordered code surface; preserve their smaller corner treatment.

### Search

Search has a dedicated page, reached from the sidebar, documentation entry,
or the `/` shortcut outside editable fields. The field has a persistent
label, input corners, a page-colored surface, a stronger control border,
and the shared visible focus outline. Search, clear, and retry are ordinary
controls; results are a readable link list with short prose excerpts.

Loading, result counts, no results, and failures use a live status message.
Keep queries in place on failure, offer retry and browse paths, and label
English-only results in Portuguese search. Member and staff searches use
separate indexes; the search page introduces no new visual identity.

### Agent icon dock

After the task examples, the member index groups agent setup links in a
bordered dock (`--docs-icon-plate`: `--rp-surface-page` in light, `--rp-cane-100` in dark so monochrome marks keep contrast without hardcoded hex fills). Each icon and label (`0.8125rem`, `1.4` line-height) share one link to the relevant heading
in the reader’s language. The ten slots form
two rows of five from 28rem and wrap to fit narrower screens. Pointer
proximity scales icons only with hover support and no reduced-motion request;
the transform transition is 130ms ease-out (`requestAnimationFrame` throttled). Slots stay stationary. Task examples also attach `.ask-copy` quick-copy buttons.

Recipe-gallery selectors exist in the stylesheet, but their page markup is
supplied outside this local build. Search highlights matched words safely via DOM `<mark>` nodes. The standalone
network badge has its own system-font contract in `theme/badge.css` (`3px` focus outline matching light `#914215` / dark `#e8884a`, `.rpd-badge__eyebrow >= 0.75rem`); do not apply it to article text.

## Do's and Don'ts

### Do:

- **Do** use the existing semantic color variables and preserve both themes.
- **Do** keep agent prompts in Lexend and technical syntax in monospace.
- **Do** preserve reading measure, local table scrolling, and phone navigation.
- **Do** retain visible focus, selection semantics, and localized copy feedback.
- **Do** keep existing documentation panels flat and separated by tone or borders.

### Don't:

- **Don't** hard-code light surfaces into components that must follow dark mode.
- **Don't** replace underlined article links with color-only cues.
- **Don't** shrink the existing control targets to fit a narrow header.
- **Don't** animate agent icons when reduced motion is requested.
- **Don't** invent component APIs from unused tokens or gallery-only CSS.
