# Site specification

marcusbaw.com is Marcus Baw's personal site and the canonical home for everything about him. It replaces the 2023 Hugo site and grows over time into an archive of his work: presentations, CV, blog, media appearances and press, projects, publications, and the personal side (making and music).

It also takes over the personal content currently on the Baw Medical forum (bawmedical.co.uk): the `cv`, `blog` and `marcus-baw` categories. Baw Medical's business content (the `services` category) stays on the forum. See "Migration from bawmedical.co.uk" below and the per-topic inventory in `forum-migration.md`.

## Principles

- Ship a small site that looks finished, then migrate content in one content type and one year at a time. No big-bang migration.
- marcusbaw.com is canonical. Once an item has moved here, the forum copy is retired and redirected, so there is only ever one copy.
- This repository owns the writing: CV, posts, talk pages and the other section pages. It does not own decks. Each deck stays where Marcus made it, in its own deck repo with its own GitHub Pages URL, and the site indexes, embeds and links to it (Q3).
- Every current talk has a short URL that can be read aloud or typed at an AV desk.
- Content is plain Markdown and static HTML, so it survives a change of site generator.
- Video and other large binaries are never committed.
- Publish only material Marcus has the right to publish, and nothing containing patient-identifiable information.
- URLs that already exist on marcusbaw.com keep working through redirects.

## Stack

- **Generator:** Zensical, configured in `mkdocs.yml` as house-style `docs.md` specifies, with `theme.variant: modern`. Pin `zensical` in `requirements.txt` at a current version confirmed at implementation time, and no lower than the highest "native since" version of any plugin enabled.
- **Plugins for the first release:** `blog`, `redirects`, `rss` and `tags` (search is on by default). All four were native in Zensical by 0.0.65; the current release on 4 December 2026 is 0.1.5. Zensical has no `social` plugin, so Open Graph tags and a social card come from a small `overrides/main.html`, as on the OHTF site. Everything else must be justified when added. Zensical does not run custom MkDocs plugins or `gen-files`, so any generated content comes from scripts in `s/` that run before `zensical build`.
- **Scripts:** `s/docs` runs `zensical serve` on the first free port in 8000-8030 and opens the browser, as house-style `docs.md` and `scripts.md` describe. `s/build` runs `zensical build --clean` followed by `s/discovery.py`. `s/check-docs-nav` fails on pages missing from the nav.
- **Deployment:** `.github/workflows/pages.yml` builds with Python and `s/build --strict` and deploys `site/` with the artifact-based GitHub Pages deploy, on pushes to `live` (and `main`, should one ever exist). `.github/workflows/ci.yml` runs the nav check, a strict build, REUSE and zizmor on every push and pull request. Revalidate every action SHA before changing it.
- **Domain:** `docs/CNAME` contains `marcusbaw.com`. GitHub serves the apex and redirects `www`. Do not touch the `_atproto.marcusbaw.com` TXT record, which verifies the `@marcusbaw.com` Bluesky handle.
- **Removed at cutover (4 December 2026):** Hugo config, layouts, theme files, `netlify.toml`, the StaticCMS admin under `static/admin/`, and vendored Bootstrap, jQuery and Glyphicons. They stay in Git history; commit `50ad564` is the last Hugo state.
- **Default branch:** `live`, not house style's `main`. It predates this rebuild and the Pages deploy and links depend on it; renaming it is not worth the churn.

## Search and agent discovery

The production build uses the sitemap to identify canonical pages (R43-R46). Keep HTML as the citation URL. The post-build step disambiguates repeated talk titles by event and year, numbers blog archive pages and keeps social metadata in sync. `robots.txt` advertises the sitemap and preserves open crawling. It makes no separate decision on model training. Use the latest Git commit date of the underlying Markdown for `lastmod`, omitting dirty sources, shallow history and generated blog and tag indexes. A talk's delivery date and a post's publication date remain separate from edits.

Each page embeds JSON-LD with stable identifiers `https://marcusbaw.com/#marcus-baw` and `https://marcusbaw.com/#website`. Use `ProfilePage` for the home page and CV, `BlogPosting` for posts, `PresentationDigitalDocument` for available decks and `Event` only for named events with an exact date. A collection may list works by other authors. The site author does not automatically own them.

`llms.txt` points to selected sections and `content.json` lists every canonical page with its Markdown URL. Each `index.md` is generated from the rendered article, with absolute links. Beautiful Soup isolates public content including the template's introduction, and markdownify preserves headings, tables and code. This avoids copying private source comments, raw front matter and site navigation. The generated Markdown and inventory share a single route map. The feeds for recent posts are independent of this inventory.

Search performance (R47) is checked separately from builds, using [the monitoring procedure](../s/README.md#ssearch-performance). Keep private reports and access tokens out of the site.

## Information architecture

Top-level tabs are organised by content type. Years appear in the sidebar inside Presentations.

| Tab | Path | First release |
| --- | --- | --- |
| Home | `/` | Yes |
| CV | `/cv/` | Yes |
| Timeline | `/timeline/` | Under CV. Combine selected public milestones with all published posts and talks, oldest first. Preserve date precision and link to the sources. |
| Presentations | `/presentations/` | Yes, 2026 only |
| Media | `/media/` | Later: appearances (podcasts, webinars, panel debates, broadcast interviews) and press (articles that quote or cover Marcus) |
| Blog | `/blog/` | Yes, two migrated Hugo posts; the 40 forum posts follow (R30) |
| Projects | `/projects/` | Yes (R21). Keep existing heading anchors when adding a dedicated project page. |
| Publications | `/publications/` | Yes (R22) |
| YouTube | `/youtube/`, `/youtube/topics/` | Yes (R39): every Everything Digital Health episode |
| Making | `/making/`, `/making/wood-wash/` | Yes (R32): Instructables builds as photo cards, and Wood Wash as its own page |
| Music | `/music/` | Yes (R32): recordings Marcus plays guitar on, and Cawoodstock |

Nav order: Home, CV, Presentations, Projects, Publications, Media, YouTube, Blog, Making, Music, then Topics. The eleven tabs fit on one row at desktop widths (checked from 1220 px, where tabs appear); below 76.25em the theme moves them into the drawer menu.

Topics (R48) gives readers a route through the archive by subject. Each page under `/topics/` connects selected work across sections and explains how it fits together. Keep these selections editorial. The full tag listing (R17) stays at `/tags/`, linked from the Topics menu and index.

Decision: tabs by type, not by year. The first idea was a top tab per year for a presentations-only site, but with several content types and talks spread over more than 20 years, year tabs would crowd out the other sections.

Decision (4 December 2026, Marcus): inside Presentations, each year is a top-level item in the left sidebar and folds open to show its talks; only the current page's year is open. This replaces the earlier plan to group years into decades (R19): the list of years is long but scannable, and search covers the rest. The `navigation.sections` feature is off so that sections fold rather than render as fixed headings.

## Presentations

### Layout

```text
docs/presentations/
|-- index.md            all talks, newest first
`-- 2026/
    |-- index.md        year page
    `-- <slug>.md       talk page
```

The talk slug is the presentations-workspace folder name without its `YYYY-` prefix, for example `2026-digital-pews-pcht2026` becomes `/presentations/2026/digital-pews-pcht2026/`. Slugs are lowercased and keep only letters, digits and hyphens, and a long or unclear folder name may be shortened (`2025-child-health-tech-conference-cht2025-presentation-slides` became `rcpch-incubator-cht2025`). When two folders hold the same talk (a deck and its recording, or a deck and a copy), they share one talk page.

### Talk pages

A talk page is an ordinary Markdown page in this Zensical site, one per talk, built like any other documentation page. It is the site's index entry for a talk: when and where it was given, what it was about, and the deck itself embedded so a visitor can flick through it without leaving the site. No template override or macro is needed.

Each talk page's front matter is the single source of its details: `title`, `description`, `date` (only when exact), `when` (as displayed: a date, a month or a year), `event`, `location`, `with`, `nav_title` (the short sidebar title), `slides` (the deck's URL), `pdf` (a file beside the page), `recording` (a public URL), `short_url`, `format` (optional: `panel` for a panel discussion with no slides) and `tags`. `s/sync-talks` generates the year pages, the list on the Presentations page and the Presentations nav in `mkdocs.yml` from it; CI and the pre-commit hook run `s/sync-talks --check`. `s/new-talk` creates a new talk page and registers its short URL. The page body repeats the details in prose, written once when the page is created.

```markdown
---
title: Open source is the only way you'll get digital PEWS charts everywhere
description: Why an openly maintained chart is the realistic route to digital PEWS in every trust.
date: 2026-12-03
when: "3 December 2026"
event: "RCPCH Paediatric Clinical Health Technology conference (PCHT 2026)"
location: "Sheffield"
nav_title: "Digital PEWS everywhere (PCHT 2026)"
slides: https://ohtf.github.io/pcht2026/
short_url: pews
tags: [child-health, open-source, clinical-safety]
---

# Open source is the only way you'll get digital PEWS charts everywhere

**3 December 2026**, RCPCH Paediatric Clinical Health Technology conference (PCHT 2026), Sheffield.

One-paragraph summary of the talk.

[Open slides](https://ohtf.github.io/pcht2026/){ .md-button .md-button--primary } Short URL: `marcusbaw.com/pews`

<div class="deck-embed">
<iframe src="https://ohtf.github.io/pcht2026/" title="Slides: Open source is the only way you'll get digital PEWS charts everywhere" allow="fullscreen" loading="lazy"></iframe>
</div>

- Source: <https://github.com/ohtf/pcht2026>
- PDF, recording: where they exist.
```

R3 result (4 December 2026): a cross-origin GitHub Pages deck embeds cleanly in a Markdown talk page with no template override. GitHub Pages sends no frame-blocking headers, the deck's own controls work inside the frame, and Marp decks also need `screen-wake-lock` in the iframe's `allow` list to avoid a console error. The `redirects` plugin writes an HTML redirect page for an external URL, and `/pews` and `/pews/` both reached the deck in Chromium.

A talk whose deck has no public web home still gets a talk page. If its PDF has been cleared (see PDFs of decks below), the page shows the first slide linking to the PDF and an "Open slides (PDF)" button; otherwise it says "Slides: not online yet". Unknown details are left out rather than guessed: a talk with no recorded event shows only its date.

Every talk page has, in this order: title; date, event and location; a one-paragraph summary; an "Open slides" button with the short URL shown as text; the embedded deck in a 16:9 `deck-embed` frame (styled in `extra.css`); then links to the PDF, recording and source where they exist. Tags come from front matter. A PDF-only deck shows a first-page image linking to the PDF instead of an iframe; a Google Slides deck embeds its publish-to-web URL.

### Searchable slide text (R49)

Talk pages with public slides end with `## Slide text`. Select short passages that help someone find the talk by a term used on a slide. Link each to its PDF page (`#page=N`, counting from 1, including animation steps) or the corresponding slide in a public web deck. Keep period claims in context. Mark image descriptions explicitly. These are extracts, not transcripts of the speaker.

Use only cleared, visible material. Compare the extracted text with the deck, correct broken ligatures and line breaks, and normalise capitals and punctuation for reading. Leave out speaker notes, hidden slides, personal details, third-party quotations and unreviewed OCR. Keep the existing rights and attribution of the deck. The [extraction procedure](../s/README.md#ssync-talks) runs locally when editing a talk. The build indexes the reviewed Markdown and exposes the section URL as `slide_text` in `content.json`.

### Where decks live

Decision (Q25, 8 December 2026): Marcus's own web decks live in `pacharanero/presentations` and publish at `https://slides.marcusbaw.com/<year>-<slug>/`, where `<slug>` is the talk page's slug. Its specification owns the deck inventory and legacy redirects. This site owns the talk pages and PDFs, not the web decks.

Selected OHTF decks, starting with the PCHT 2026 Digital PEWS talk, can be imported into `pacharanero/presentations`. The talk page and short URL then use the imported copy, and the original OHTF URL stays online. RCPCH-owned decks and Google Slides stay on their existing hosts. A deck that exists only in the presentations workspace cannot be linked until it has a public home.

### PDFs of decks

Decision (Q19 and R25, 4 December 2026): PDFs live in this repository next to their talk page, `docs/presentations/<year>/<slug>.pdf`, compressed with Ghostscript (`/ebook`). This is the one exception to "the site does not host decks": a PDF is a static record, not a deck project. Two kinds:

- **The only copy online**, for decks with no web home. The talk page shows the first slide (`<slug>.webp`) linking to the PDF.
- **A snapshot of a live web deck**, offered as "Slides as PDF: download" so the talk survives if the deck breaks. Reveal.js decks are printed with Reveal's `?print-pdf` mode through Chromium; DeckTape loops on the older decks.

Every PDF is checked page by page before it is committed: a text scan for NHS numbers, dates of birth and similar, then a visual check of every page for clinical-system screenshots (demo patients are fine; real clinicians' names, practice addresses and phone numbers are not), photographs of people and third-party material. A deck is held back when it shows real patient record content, real clinicians' names or contact details, or identifiable children without consent. Marcus decided on 6 December 2026 (Q21) that third-party images used to illustrate and comment within a talk are acceptable (fair dealing for criticism, review and quotation, which is the UK counterpart of fair use), that co-presented decks may be published, and that decks public for years without complaint need no extra caution. PDFs and cover images carry `LicenseRef-Slides` (`LICENSES/LicenseRef-Slides.txt`): Marcus's own words are CC-BY-SA-4.0, third-party material is not licensed for reuse.

### Tags

Decision (R17, 4 December 2026, proposed for Marcus's review): a fixed vocabulary of 14 tags, enforced by `tags_allowed` in `mkdocs.yml`: `best-practice-as-code`, `child-health`, `clinical-medicine`, `clinical-safety`, `community`, `general-practice`, `growth-charts`, `health-data`, `interoperability`, `making` (added 7 December 2026 for Making pages), `nhs-it`, `open-source`, `productivity`, `usability`. Every talk and post has at least one. `/tags/` lists them; the old Hugo tag URLs redirect there.

### Short URLs

Decision (Q1, Q2 and Q3, 4 December 2026):

- Every current talk has a short URL at the top level, such as `marcusbaw.com/pews`, created with the `redirects` plugin. Older talks get one only if they need it.
- A short URL opens the deck directly, because it is what the AV desk and the audience type. Where the deck repo is Marcus's own, its final slide links to the talk page.
- GitHub Pages cannot issue server-side redirects, so these are HTML pages that redirect in the browser. Test them in an ordinary browser before relying on them at an event.
- Reserved top-level names that a short URL must never use: `cv`, `timeline`, `blog`, `presentations`, `projects`, `publications`, `media`, `making`, `music`, `recipes`, `tags`, `topics`, `youtube`, `assets`, `search`, `stylesheets`, `feed_rss_created.xml`, `feed_rss_updated.xml`, `feed_json_created.json`, `feed_json_updated.json`, `rss.xsl`, `search.json`, `sitemap.xml`, `robots.txt`, `llms.txt`, `index.md`, `content.json`, `redirect.json`, `404.html`, `CNAME`, and the old Hugo paths that now redirect: `about`, `archive`, `posts`, `_posts`, `categories`, `series`, `page`. Add any new top-level path here when it is created.
- Short URLs in use: `pews` (PCHT 2026).

### Rejected alternative: user-site custom domain

GitHub serves every project Pages site owned by an account under the custom domain of that account's user site. If this repository became `pacharanero/pacharanero.github.io` with domain `marcusbaw.com`, every deck repo would appear at `marcusbaw.com/<repo>/` with no copying.

This is not adopted. It would move every `pacharanero` project Pages site, including tool documentation, under marcusbaw.com, and it needs a repository rename. Short URLs solve the AV-desk problem without either change. Revisit it only through Q11.

## Home page

- Name, the one-line description from the CV ("Clinical informatician, clinical safety officer and software developer"), and a photo stored in this repo (not loaded from Gravatar).
- Two or three short paragraphs drawn from the CV profile.
- A "Recent" list of the latest talks and, once there are new ones, posts.
- Keep the black and white headshot also used on the OHTF Advisers page (`docs/assets/marcus-baw.jpg`) on the home page and in social previews (Q13, confirmed 11 December 2026).
- Links to the site's own sections (CV, Presentations, Blog), then two link groups, decided in Q7:
  - **Profiles:** GitHub ([`pacharanero`](https://github.com/pacharanero)), LinkedIn ([`marcusbaw`](https://www.linkedin.com/in/marcusbaw/), not the old `marcus-baw-74418118b` URL in the Hugo config), Bluesky ([`@marcusbaw.com`](https://bsky.app/profile/marcusbaw.com)), Mastodon ([`@marcusbaw@mastodon.social`](https://mastodon.social/@marcusbaw), no longer `hachyderm.io`) and X ([`@marcus_baw`](https://x.com/marcus_baw)), plus email (`marcus@marcusbaw.com`).
  - **Organisations Marcus founded or runs:** Open Health Technology Foundation ([openhealthtechnology.org](https://openhealthtechnology.org/)), Koloki Ltd ([koloki.co](https://koloki.co/)) and Baw Medical ([bawmedical.co.uk](https://bawmedical.co.uk/)). Each gets a one-line description of Marcus's role.
- Directory badges sit under the intro's buttons, from `intro.badges` in `docs/index.md` (image, alt, link, width, height). Each image is a local copy, so the page makes no third-party request, and links to the listing that awards it. First: the Clinicians That Code "verified builder" badge (9 December 2026), linking to Marcus's entry in their directory. The same badge is on the GitHub profile README.
- The same profile links appear in the footer on every page through `extra.social`, with `rel="me"` on the Mastodon link so Mastodon can verify the site.
- A theme override template for the home page that hides the documentation sidebars, so the page reads as a personal site. Keep the override small; content stays in Markdown.
- Follow house-style `ui.md`: concrete copy, no generic SaaS hero or card grid, WCAG 2.2 AA, and checks of the rendered page on mobile, tablet and desktop before calling it done.

## Visual identity

Decision (Q6, 4 December 2026): the site has its own Marcus Baw identity rather than reusing the Solarized deck theme. It must look clearly different from the Open Health Technology Foundation site, which uses a deep surgical green (`#0d4a3b`) and Atkinson Hyperlegible.

- **Character:** earth tones in dusty, muted variants, never bright or saturated. Olive leads; aubergine, brown and burnt orange support it on a warm beige paper background.
- **Type:** Oswald for headings and short display text, self-hosted (OFL) so no request goes to Google Fonts, with `Arial Narrow, Arial, sans-serif` fallbacks. Body text uses the system sans-serif stack, so only one web font loads. Set `theme.font: false` and declare the faces in `docs/stylesheets/fonts.css`, as the OHTF site does.
- **Schemes:** light and dark, following `prefers-color-scheme`, with a toggle in the header.
- **Decks stay Solarized.** House-style `presentations.md` keeps Solarized and Oswald for decks. The shared Oswald headings are the visual link between site and decks; the palettes differ deliberately. Decks are not restyled to match the site.
- **Mark (HS-8):** Marcus chose Splice on 22 December 2026. The shared stem keeps both initials legible at favicon size and the transparent background avoids a visible tile on the dark header. The master is `projects/marcusbaw-mark/round-2/a-splice.svg` in Designer. The site copy (`docs/assets/mb-mark.svg`) uses the same paths, with a paper-coloured `#header` variant for the olive navigation bar and an adaptive favicon.
- **Tokens** live only in the `:root` block of `docs/stylesheets/extra.css`, mapped onto Zensical's `primary: custom` and `accent: custom` palette hooks. The values below are the R4 starting point. Contrast is WCAG 2.1 ratio against the scheme background unless stated.

| Token | Light | Use | Contrast | Dark | Contrast |
| --- | --- | --- | --- | --- | --- |
| Background (paper) | `#f3eee2` | page | - | `#1e1c17` | - |
| Surface | `#e8e0ce` | code, admonitions, tags | - | `#29261f` | - |
| Ink | `#2b2720` | body text | 12.8 | `#e9e2d1` | 13.2 |
| Muted | `#5c5447` | dates, metadata | 6.5 | `#b5ac98` | 7.6 |
| Olive | `#5c6435` | header bar, primary buttons | paper text on it 5.5 | `#4f5630` | ink text on it 6.0 |
| Deep olive / light olive | `#454b27` | headings | 7.9 | `#b3bc86` | 8.5 |
| Aubergine | `#5e3b52` | links | 8.2 | `#cda7bf` | 8.0 |
| Brown | `#6e4f38` | secondary text accents | 6.4 | `#c8a587` | 7.5 |
| Burnt orange | `#a4552a` | focus ring, active tab, hover underline, admonition rule | 4.6 | `#de9161` | 6.8 |
| Border | `#cfc5ae` | rules and dividers (decorative) | 1.5 | `#433e33` | 1.6 |

Burnt orange passes AA for text on paper only narrowly, so in the light scheme it is used for non-text indicators (which need 3:1) and never for body-size text. A local preview of these tokens, with a mock talk page in both schemes, is in `.private/brand/palette-preview.html` (not committed). R4 re-checks every pair in the built site, including link-on-surface and text-on-olive in the header and tabs.

## CV

- Source: the "Dr Marcus Baw - CV 2026" topic on bawmedical.co.uk (<https://bawmedical.co.uk/t/dr-marcus-baw-cv-2026/12>, raw Markdown at <https://bawmedical.co.uk/raw/12>), last updated September 2026. Migrate it to `docs/cv/index.md` without changing its content, then update it as a separate change.
- The CV is full and public. It never includes a home address or personal phone number. Decision (Q9): it keeps the GMC and Irish Medical Council registration numbers. Its contact email becomes `marcus@marcusbaw.com` (the domain's mail is already routed through Proton Mail) in the R14 update, not in the R9 migration.
- R14 adds what has changed since September 2026: Marcus founded the Open Health Technology Foundation (Open Health Technology CIC) and is its founder and director; he is founder and director of Koloki Ltd; he was a Clinical Specialist Adviser in NHS England's Digital Vaccinations Programme from March to June 2026; and he gave the PCHT 2026 talk on 3 December 2026.
- Later, the CV's talks and publications sections link to their site pages, and a PDF CV is produced from the same source (R16). Use WeasyPrint or a print stylesheet; the `with-pdf` plugin is unsupported in Zensical.
- After launch, the three CV topics on bawmedical.co.uk are retired and redirected to `marcusbaw.com/cv/` like every other migrated topic (R34). That is a public change on another site and needs Marcus's approval.

## Related work (R50)

The production build appends a Related section to posts and talks after collecting the public pages. A guide that links to both works takes priority. Otherwise, suggestions need a shared tag. Shared words in titles and descriptions give more weight to specific terms. Show at most one post, one talk and one guide that includes this page. Skip links already in the body. Keep navigation out of article text, feeds and the search index. Use `s/build --strict` to preview the result, since `s/docs` serves Zensical without post-processing.

## Blog

- Uses the Zensical `blog` plugin with posts in `docs/blog/posts/` and the default `{date}/{slug}` URLs. The `rss` plugin publishes the feed.
- Decision (7 December 2026): the sidebar lists every post by title, newest first, because readers look for a post by its title or topic, not its year. `s/sync-blog` generates that part of the nav from the posts (`nav_title` if set, for long titles, else the heading), and CI checks it. The plugin's year archive is off (`archive: false`). Topics are covered by the Tags page and search.
- Migrate the two real posts from `content/_posts/blog/`: "Palantir FDP Debate @ Rewired" (21 September 2023) and "FDP Palantir Debate Part 2" (20 September 2023). Keep their text as published; Q10 covers typo fixes.
- Do not migrate `sample-post.md` or `content/posts/test-post/`, which are template leftovers.
- The forum's blog posts joined these on 7 December 2026 with their original dates (R30). Each carries `forum_topic: <id>` in its front matter, keeps the forum topic's slug, and has a `<!-- more -->` marker after its first paragraph of prose so the blog index shows an excerpt. Images and attachments sit in a folder named after the post's slug, beside it.
- Posts from Open Health Hub (Q23) are curated rather than imported verbatim (first two on 8 December 2026: OHH-1 and OHH-2 in `other-writing.md`). Each carries `ohh_topic: <id>`, keeps its original date, and ends with a source note linking to the discussion, which stays on Open Health Hub. Marcus's text is kept as he wrote it: only clear typos are fixed, and no connecting prose, rewritten leads or captions are added in his voice, because readers should not suspect it of being machine-written (Marcus, 9 December 2026). Only his own words are used; everything by other people stays on the forum, at most pointed to in a few neutral words. A "What happened next" section quotes his later replies with their dates. Screenshots are checked for patient details and blurred, here and in the Open Health Hub original.
- Essay components for long-form posts live in `extra.css` (Essay components), and each degrades to plain Markdown structure: a `{ .standfirst }` opening paragraph (shown at normal size as the index excerpt), `point-list` (hairline-separated points with run-in bold leads), `term-contrast`, `pull-quote` (Marcus's own words only), `timeline` (a dated rail; see below), `reason-list` (display numerals), `autosuggest` (screenshot figures that pair what was typed with what the system did) and `source-note`.
- Decision (9 December 2026, Marcus): **any sequence of time-based events uses the timeline**: dots on a rail, oldest first, burnt orange rings with the last one filled. Two forms, both in `extra.css`:
  - `<div class="timeline" markdown>` around a Markdown list whose items start with `<time datetime="…">` and a short text, for brief events (the "What happened next" section of *An Open Clinical Terminology?*).
  - `<div class="timeline-sections" markdown>` around a run of dated sections, where each event is a heading with prose under it: the top heading level inside gets the dots, so headings and the page contents are unchanged. Used for histories told year by year (*SAFETY.md*, *NHS Staff WiFi - an overview*) and for posts with more than one dated update (*Royal Colleges 3.0*, *Open Source Is The Only Way For Medicine*, the MagicMouse post). A post with a single "Update" is not a sequence and stays as it is.

### Blog layout checks (R51-R53)

When changing blog styles or upgrading Zensical, check these pages in the built site:

- At 320 and 390 px, the [NHS messaging post](../docs/blog/posts/the-nhs-npfit-messaging-implementation-manual-mim.md) must fit without horizontal scrolling. The whole discussion link should wrap inside the source note.
- Give each image its original `width` and `height` in the Markdown attribute list. Add `loading="lazy"` only for images below the first screen on phone, tablet and desktop. On the Linux launchers post, check that the first screenshot loads immediately and the text below it stays in place.
- On the GP computing museum post, check that the previous link's accessible name includes “Wigan & Leigh” even at widths where only the arrow appears.

## Migration from bawmedical.co.uk

Decision (4 December 2026): the `cv`, `blog` and `marcus-baw` categories move here in full, including the personal items. `services` stays on the forum. `forum-migration.md` lists every topic with its proposed target section and tracks its state.

### Moving a topic

- `s/import-forum-topic <id> <target>` (R28), a Python script with an SPDX header (house style puts repeated-process scripts in `s/`, never `tools/`), fetches `https://bawmedical.co.uk/raw/<id>` and writes a page with front matter: `title`, `date` (the topic's creation date), `forum_topic: <id>` and the section's usual fields. It folds Marcus's own follow-up posts into the page as dated "Update" sections, downloads uploads into the page's folder (through the forum's public `/uploads/short-url/` addresses), and turns onebox lines and other bare URLs into links. It refuses a topic with posts by anyone other than Marcus, notes uploads already missing from the forum in the text, and reports images that need alt text and links that still point at the forum. It is written in Python, because Python is already in the toolchain for Zensical and this is a one-purpose import script rather than a CLI product. It reads only public URLs and needs no credentials.
- Imported text is kept as published, apart from Discourse-specific markup that does not render outside Discourse. Content edits are separate commits.
- Each imported page shows its original date. It does not say "originally posted on bawmedical.co.uk": marcusbaw.com is the canonical copy.
- A topic moves in the same commit as its redirect entry, so its old forum URL can be pointed at a page that exists.

### Retiring the forum copy

- Once the destination is live and checked, keep the existing forum topic and replace Marcus's first post with a one-line link to the new page. Back up the original locally first, leave other people's replies alone and close the topic to new replies. Review Marcus's own follow-ups separately so they do not duplicate the migrated post.
- Older soft-deleted topics have permalinks for `t/<slug>/<id>` and `t/<id>`. A signed-out reader can get a 301, while an admin can still see the deleted topic. Topic 80 became public again after its first post was edited, including its old replies, and public edit history is enabled. Do not edit or restore other soft-deleted topics in bulk until both the replies and the revision history can be handled safely (R41). Keep their existing permalinks in the meantime.
- Empty categories are kept, with a one-line description pointing to the new section (`forum-migration.md`, Category pages). A category's definition topic cannot be deleted, so where one held migrated content (topic 12, the CV) it becomes the pointer instead.
- An agent runs the retire script (Q18), through the `dsc` Discourse CLI and its configured credentials; no API key is passed into an agent session.
- Retiring is a public change on another site. It runs in batches (R34), each approved by Marcus, with a dry run that lists the topics, their reply check, and the target URLs first.

## Redirects from the Hugo site

| Old URL | New target |
| --- | --- |
| `/_posts/blog/palantir-fdp-debate-rewired/` | the migrated post |
| `/_posts/blog/fdp-palantir-debate-part-2/` | the migrated post |
| `/about/` | `/` |
| `/archive/` | `/blog/` |
| `/tags/<tag>/` for the Hugo tags | `/blog/` until the tags index exists |

The old RSS feed at `/index.xml` cannot be redirected with an HTML page. Accept that it breaks; it has only template content and two posts from 2023.

## YouTube

Decision (R39, 6 December 2026): a top-level YouTube tab lists every episode of Marcus's channel, Everything Digital Health, in two views: `/youtube/`, newest first by year with the latest episode featured, and `/youtube/topics/`, grouped by the channel's own playlists (an episode can appear under several; episodes in none are listed under "Other episodes").

- `s/sync-youtube --fetch` reads the channel with a pinned yt-dlp, records episodes and playlists in `data/youtube.yml`, and downloads each thumbnail into `docs/youtube/thumbs/` as a 640x360 WebP. Run it after publishing an episode or changing playlists. `s/sync-youtube --check` runs in CI and the pre-commit hook without network access.
- Topic headings and their order are set in the script (`TOPICS`). The "binge watch" playlist, the audio-only copies and the playlist of other channels' videos are left out (`IGNORED`); `--fetch` reports any new playlist until it is placed in one or the other.
- Privacy: the pages load nothing from YouTube until a visitor plays an episode. Each card is a link to the episode on YouTube; `javascripts/youtube.js` swaps it for a `youtube-nocookie.com` player in place on click. Ctrl- or Cmd-click still opens YouTube.
- A talk's own recording, where it is on the channel, is also linked from the talk page with `recording:`.
- Thumbnails carry `LicenseRef-Slides`, because they can show guests and third-party logos.

## Marcus's other sites

Some of Marcus's content lives on other sites. The home page's Elsewhere list links to each, and a top-level redirect gives it a memorable address on this domain. The redirect stays when the content moves here, so links made today keep working.

- **Recipes:** `marcusbaw.com/recipes/` redirects to `https://pacharanero.github.io/recipes/` (the `pacharanero/recipes` repo: recipes, brewing notes, guides and cocktails; 274 pages, also built with Zensical). It may later merge into this site (R38).

## Media and size budget

- Never commit video or audio. Host recordings on YouTube, Vimeo or the Internet Archive and embed or link them. The Internet Archive is preferred for old recordings Marcus wants preserved.
- No single committed file over 10 MB without a reason recorded in the commit message. GitHub rejects files over 100 MB.
- Keep the built site well under GitHub Pages' 1 GB limit. Aim for under 500 MB, and add a CI size check once images and PDFs from earlier years arrive (R26).
- Old pptx/odp decks have no web home. R18 exports a PDF of each once with LibreOffice; whether those PDFs live in a deck repo or here, as the one exception to "the site does not host decks", is decided when R18 starts (Q19).

## Rights and privacy

- Press items are other people's articles. Their entries give the headline, publication, date, a short attributed quotation where it helps, and a link. Never copy the full article text, even where the forum post did. Link to an Internet Archive snapshot alongside the original where the original is at risk of disappearing.
- Do not publish other people's slides or recordings without their permission. The 2025 Child Health Tech conference folder contains other speakers' material.
- Clinical-system screenshots in the decks use the suppliers' demo patients (Q22). What can still identify someone is a real clinician's name, a practice address or a phone number in a banner or status bar, so check those too.
- Review pre-2010 clinical talks for patient-identifiable images or case details before publishing them. Until each is reviewed, these talks have talk pages but no slides online; at least one (carbon monoxide poisoning, 2003) includes a case history.
- Written work in the presentations workspace that was not a talk (a 1998 essay, the 1999 Cohen Prize case report, 2001 bradycardia notes and 2004 salicylate teaching notes) is not published. The 1999 report contains patient details and must never be published.
- Keep existing caveats with their talks, such as the PEWS deck's note that its chart is pre-alpha and its patient data synthetic.
- Each talk is published deliberately. A talk not yet cleared stays out of the repo rather than sitting in it as a draft.
- Not public (Q4): the 2026 GitEHR pitch deck. Not talks, because they were never delivered (Q5): the 2026 NHS data centres deck, the 2026 `sct` walkthrough and the digital preservation draft. None of these appears on the site unless Marcus decides otherwise.

## Licensing

Decision (Q8, 4 December 2026): the copyright holder is `Marcus Baw`, and the whole repository is CC-BY-SA-4.0: content, templates, CSS and the small scripts in `s/` and `tools/`. This follows the OHTF site, which licenses its templates and CSS the same way. House-style `licensing.md` expects code to have a separately chosen software licence; this repository's chosen exception is that its code is small site glue, not a reusable product, so one licence for everything is simpler. Record it in a root `LICENSE`, `REUSE.toml`, SPDX headers, the `mkdocs.yml` copyright line and the README.

## Definition of done for the first release

- `s/build` succeeds with no warnings.
- Home, CV, Presentations (2026), and Blog render correctly at phone, tablet and desktop widths, and pass WCAG 2.2 AA contrast.
- Every published 2026 talk has a talk page, a working embedded preview, and a short URL that opens its deck.
- Every Hugo URL in the redirect table resolves.
- `marcusbaw.com` serves the new site over HTTPS, `www` redirects to the apex, and the Bluesky handle still verifies.
- The README describes the Zensical site, not Hugo.
