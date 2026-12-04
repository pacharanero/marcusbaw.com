# Site specification

marcusbaw.com is Marcus Baw's personal site and the canonical home for everything about him. It replaces the 2023 Hugo site and grows over time into an archive of his work: presentations, CV, blog, media appearances and press, projects, publications, and the personal side (making and music).

It also takes over the personal content currently on the Baw Medical forum (bawmedical.co.uk): the `cv`, `blog` and `marcus-baw` categories. Baw Medical's business content (the `services` category) stays on the forum. See "Migration from bawmedical.co.uk" below and the per-topic inventory in `forum-migration.md`.

## Principles

- Ship a small site that looks finished, then migrate content in one content type and one year at a time. No big-bang migration.
- marcusbaw.com is canonical. Once an item has moved here, the forum copy is retired and redirected, so there is only ever one copy.
- This repository owns content by default. A talk whose deck already lives in a deck repo, particularly one owned by an organisation such as `ohtf`, stays there and is embedded.
- Every talk has a short URL that can be read aloud or typed at an AV desk.
- Content is plain Markdown and static HTML, so it survives a change of site generator.
- Video and other large binaries are never committed.
- Publish only material Marcus has the right to publish, and nothing containing patient-identifiable information.
- URLs that already exist on marcusbaw.com keep working through redirects.

## Stack

- **Generator:** Zensical, configured in `mkdocs.yml` as house-style `docs.md` specifies, with `theme.variant: modern`. Pin `zensical` in `requirements.txt` at a current version confirmed at implementation time, and no lower than the highest "native since" version of any plugin enabled.
- **Plugins for the first release:** `blog`, `redirects`, `rss` and `tags` (search is on by default). Add `social` for Open Graph cards when the landing page is done. Everything else must be justified when added. Zensical does not run custom MkDocs plugins or `gen-files`, so any generated content comes from scripts in `s/` that run before `zensical build`.
- **Scripts:** `s/serve` runs `zensical serve` on the first free port in 8000-8030, as `docs.md` describes. `s/build` runs the build, including the deck copy step described below. Both replace the Hugo scripts of the same names.
- **Deployment:** adapt the existing `.github/workflows/pages.yml`, which already uses the artifact-based GitHub Pages deploy with SHA-pinned actions. Replace the Hugo setup with Python setup, `pip install -r requirements.txt` and `s/build`, and upload `site/`. Keep the existing `live` and `main` triggers. Revalidate every action SHA before changing it.
- **Domain:** `docs/CNAME` contains `marcusbaw.com`. GitHub serves the apex and redirects `www`. Do not touch the `_atproto.marcusbaw.com` TXT record, which verifies the `@marcusbaw.com` Bluesky handle.
- **Removed at cutover:** Hugo config, layouts, theme files, `netlify.toml`, the StaticCMS admin under `static/admin/`, and vendored Bootstrap, jQuery and Glyphicons. They stay in Git history; commit `50ad564` is the last Hugo state.

## Information architecture

Top-level tabs are organised by content type. Years appear in the sidebar inside Presentations.

| Tab | Path | First release |
| --- | --- | --- |
| Home | `/` | Yes |
| CV | `/cv/` | Yes |
| Presentations | `/presentations/` | Yes, 2026 only |
| Media | `/media/` | Later: appearances (podcasts, webinars, panel debates, broadcast interviews) and press (articles that quote or cover Marcus) |
| Blog | `/blog/` | Yes, two migrated Hugo posts; the 40 forum posts follow (R30) |
| Projects | `/projects/` | Later |
| Publications | `/publications/` | Later |
| Making and music | `/making/`, `/music/` | Later: instructables and builds; guitar work and music events. One tab, two sections, last in the nav |

Professional sections come first in the nav; Making and music comes last so the site still reads as a professional home on first view. The exact tab names are open in Q16 and Q17.

Tags (`/tags/`) give the cross-cutting topic view, for example open source, clinical safety or growth charts across talks, posts, appearances and projects. They come after the first release (R17).

Decision: tabs by type, not by year. The first idea was a top tab per year for a presentations-only site, but with several content types and talks spread over about 20 years from 1998 to 2026, year tabs would crowd out the other sections. Once the Presentations sidebar holds more than about eight years, group years into decades (2020s, 2010s, 2000s, 1990s).

## Presentations

### Layout

```text
docs/presentations/
|-- index.md            all talks, newest first
`-- 2026/
    |-- index.md        year page
    `-- <slug>.md       talk page
decks/
`-- 2026/<slug>/        site-owned deck, copied verbatim into the built site
```

The talk slug is the presentations-workspace folder name without its `YYYY-` prefix, for example `2026-digital-pews-pcht2026` becomes `/presentations/2026/digital-pews-pcht2026/`.

### Talk page front matter

Every talk page uses the same front matter, so pages can be generated or listed from it later:

```yaml
---
title: Open source is the only way you'll get digital PEWS charts everywhere
description: One-sentence summary used in listings and social cards.
date: 2026-12-03
event: RCPCH Paediatric Clinical Health Technology conference (PCHT 2026)
event_url:
location: Sheffield
format: marp            # reveal | marp | pdf | google-slides | video
slides_url: https://ohtf.github.io/pcht2026/
short_url: /pews
pdf:                    # optional, URL or repo path
video:                  # optional, external URL only
source: https://github.com/ohtf/pcht2026
tags: [digital-pews, open-source]
---
```

`title`, `description` and `tags` are standard Zensical fields. The others are custom fields. They should be rendered into the talk header by a theme override template; the macros plugin, which exposes `page.meta`, is the fallback if overrides cannot do it. R3 decides which.

### Talk page content

1. Title, date, event, and location.
2. A one-paragraph summary.
3. An "Open slides" link to the slides URL, with the short URL shown as text.
4. An embedded preview of the deck in a 16:9 frame: an `iframe` with `allow="fullscreen"`, `loading="lazy"` and a `title`. PDF decks use a browser-independent viewer such as PDF.js, or a first-page image linking to the PDF. Google Slides decks use the publish-to-web embed URL.
5. Links to the PDF, video and source repository where they exist.
6. Tags.

### Where decks live

- A deck that already has a deck repo with a working Pages URL stays there. The talk page embeds the slides URL. Example: `ohtf/pcht2026`.
- A deck with no repo becomes a site-owned deck under `decks/<year>/<slug>/`. `s/build` copies it verbatim to `site/presentations/<year>/<slug>/slides/` after `zensical build`. Decks are kept out of `docs/` so that Zensical does not turn their `README.md`, `AGENTS.md` or Marp Markdown into site pages. If R3 shows that the `exclude` plugin handles this cleanly inside `docs/`, record the switch here.
- Site-owned decks pin Reveal.js to a specific CDN version as house-style `presentations.md` requires. Unpinned `reveal.js/dist` URLs are pinned when the deck is imported.
- No `node_modules`, `.private/`, screenshot tooling or editor workspace files are copied into this repo.

### Short URLs

- Every talk has a short URL at the top level, such as `marcusbaw.com/pews`, created with the `redirects` plugin.
- A short URL opens the deck directly, because it is what the AV desk and the audience type. The deck's final slide links to the talk page.
- GitHub Pages cannot issue server-side redirects, so these are HTML pages that redirect in the browser. Test them in an ordinary browser before relying on them at an event.
- Reserved top-level names that a short URL must never use: `cv`, `blog`, `presentations`, `projects`, `publications`, `media`, `making`, `music`, `tags`, `assets`, `search`, `stylesheets`, `feed_rss_created.xml`, `feed_rss_updated.xml`, `404.html`, `CNAME`. Add any new top-level path here when it is created.

### Rejected alternative: user-site custom domain

GitHub serves every project Pages site owned by an account under the custom domain of that account's user site. If this repository became `pacharanero/pacharanero.github.io` with domain `marcusbaw.com`, every deck repo would appear at `marcusbaw.com/<repo>/` with no copying.

This is not adopted. It would move every `pacharanero` project Pages site, including tool documentation, under marcusbaw.com, and it needs a repository rename. Short URLs solve the AV-desk problem without either change. Revisit it only through Q11.

## Home page

- Name, the one-line description from the CV ("Clinical informatician, clinical safety officer and software developer"), and a photo stored in this repo (not loaded from Gravatar).
- Two or three short paragraphs drawn from the CV profile.
- A "Recent" list of the latest talks and, once there are new ones, posts.
- Links to CV, Presentations, Blog, GitHub (`pacharanero`), Bluesky (`@marcusbaw.com`), Mastodon (`@marcus_baw@hachyderm.io`), LinkedIn and Baw Medical. Q7 settles the final list.
- A theme override template for the home page that hides the documentation sidebars, so the page reads as a personal site. Keep the override small; content stays in Markdown.
- Follow house-style `ui.md`: concrete copy, no generic SaaS hero or card grid, WCAG 2.2 AA, and checks of the rendered page on mobile, tablet and desktop before calling it done.

## Visual identity

Decision (Q6, 4 December 2026): the site has its own Marcus Baw identity rather than reusing the Solarized deck theme. It must look clearly different from the Open Health Technology Foundation site, which uses a deep surgical green (`#0d4a3b`) and Atkinson Hyperlegible.

- **Character:** earth tones in dusty, muted variants, never bright or saturated. Olive leads; aubergine, brown and burnt orange support it on a warm beige paper background.
- **Type:** Oswald for headings and short display text, self-hosted (OFL) so no request goes to Google Fonts, with `Arial Narrow, Arial, sans-serif` fallbacks. Body text uses the system sans-serif stack, so only one web font loads. Set `theme.font: false` and declare the faces in `docs/stylesheets/fonts.css`, as the OHTF site does.
- **Schemes:** light and dark, following `prefers-color-scheme`, with a toggle in the header.
- **Decks stay Solarized.** House-style `presentations.md` keeps Solarized and Oswald for decks. The shared Oswald headings are the visual link between site and decks; the palettes differ deliberately. Site-owned decks are not restyled to match the site.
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
- The CV is full and public. It never includes a home address or personal phone number. The contact email is the one the current CV uses. Q9 covers registration numbers.
- Later, the CV's talks and publications sections link to their site pages, and a PDF CV is produced from the same source (R16). Use WeasyPrint or a print stylesheet; the `with-pdf` plugin is unsupported in Zensical.
- After launch, the three CV topics on bawmedical.co.uk are retired and redirected to `marcusbaw.com/cv/` like every other migrated topic (R34). That is a public change on another site and needs Marcus's approval.

## Blog

- Uses the Zensical `blog` plugin with posts in `docs/blog/posts/` and the default `{date}/{slug}` URLs. The `rss` plugin publishes the feed.
- Migrate the two real posts from `content/_posts/blog/`: "Palantir FDP Debate @ Rewired" (21 September 2023) and "FDP Palantir Debate Part 2" (20 September 2023). Keep their text as published; Q10 covers typo fixes.
- Do not migrate `sample-post.md` or `content/posts/test-post/`, which are template leftovers.
- The 40 posts in the forum's `blog` category join these with their original dates (R30).

## Migration from bawmedical.co.uk

Decision (4 December 2026): the `cv`, `blog` and `marcus-baw` categories move here in full, including the personal items. `services` stays on the forum. `forum-migration.md` lists every topic with its proposed target section and tracks its state.

### Moving a topic

- `s/import-forum-topic <id> <target>` (R28), a thin wrapper around a script in `tools/`, fetches `https://bawmedical.co.uk/raw/<id>` and writes a page with front matter: `title`, `date` (the topic's creation date), `forum_topic: <id>` and the section's usual fields. It folds Marcus's own follow-up posts into the page as dated "Update" sections, downloads uploads into the page's folder (resolving Discourse `upload://` short URLs), and turns onebox lines into plain links. It is written in Python, because Python is already in the toolchain for Zensical and this is a one-purpose import script rather than a CLI product. It reads only public URLs and needs no credentials.
- Imported text is kept as published, apart from Discourse-specific markup that does not render outside Discourse. Content edits are separate commits.
- Each imported page shows its original date. It does not say "originally posted on bawmedical.co.uk": the forum copy is about to stop existing, and the date is what matters.
- A topic moves in the same commit as its redirect entry, so its old forum URL can be pointed at a page that exists.

### Retiring the forum copy

- Once the page is live on marcusbaw.com and checked, the forum topic is deleted and a Discourse permalink redirects its URL to the new page.
- Exception: if a topic has a reply from anyone other than Marcus, it is not deleted. It is closed and gets a one-line note at the top linking to the new page. None had such replies on 4 December 2026; the retire script re-checks.
- Permalinks cover `/t/<slug>/<id>`, `/t/<id>` and post-number variants such as `/t/<slug>/<id>/2`. R29 proves whether Discourse's `permalink_normalizations` setting can map all of these to one permalink per topic before any topic is deleted.
- Empty categories are kept, with a one-line description pointing to the new section, and permalinks as listed in `forum-migration.md`.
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

## Media and size budget

- Never commit video or audio. Host recordings on YouTube, Vimeo or the Internet Archive and embed or link them. The Internet Archive is preferred for old recordings Marcus wants preserved.
- No single committed file over 10 MB without a reason recorded in the commit message. GitHub rejects files over 100 MB.
- Keep the built site well under GitHub Pages' 1 GB limit. Aim for under 500 MB, and add a CI size check once decks from earlier years arrive (R26).
- PDFs for old pptx/odp decks are exported once with LibreOffice and committed.

## Rights and privacy

- Press items are other people's articles. Their entries give the headline, publication, date, a short attributed quotation where it helps, and a link. Never copy the full article text, even where the forum post did. Link to an Internet Archive snapshot alongside the original where the original is at risk of disappearing.
- Do not publish other people's slides or recordings without their permission. The 2025 Child Health Tech conference folder contains other speakers' material.
- Review pre-2010 clinical talks for patient-identifiable images or case details before publishing them.
- Keep existing caveats with their talks, such as the PEWS deck's note that its chart is pre-alpha and its patient data synthetic.
- Each talk is published deliberately. A talk not yet cleared stays out of the repo rather than sitting in it as a draft.

## Licensing

Written content is CC-BY-SA-4.0, per house style. Q8 settles the copyright holder and the licence for site code (templates, CSS and scripts). Record the decision in a root `LICENSE`, `REUSE.toml`, the `mkdocs.yml` copyright line and the README.

## Definition of done for the first release

- `s/build` succeeds with no warnings.
- Home, CV, Presentations (2026), and Blog render correctly at phone, tablet and desktop widths, and pass WCAG 2.2 AA contrast.
- Every published 2026 talk has a talk page, a working embedded preview, and a short URL that opens its deck.
- Every Hugo URL in the redirect table resolves.
- `marcusbaw.com` serves the new site over HTTPS, `www` redirects to the apex, and the Bluesky handle still verifies.
- The README describes the Zensical site, not Hugo.
