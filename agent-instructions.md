# Agent instructions

This repository is marcusbaw.com, Marcus Baw's personal website and the canonical home for his CV, presentations, media appearances, blog and, over time, the rest of his personal archive. It is a Zensical site deployed to GitHub Pages. Talk pages embed slide decks hosted elsewhere.

This file is the entry point for AI coding agents. Read it before changing anything.

## Read first

1. [README.md](README.md) - layout, setup and checks.
2. [spec/README.md](spec/README.md) - the specification and its reading order. Decisions are in `spec/site.md`, work items in `spec/roadmap.md` (stable `R` codes), open questions in `spec/queries.md` (stable `Q` codes) and terms in `spec/ubiquitous-language.md`.
3. [spec/forum-migration.md](spec/forum-migration.md) - before moving anything from bawmedical.co.uk.
4. [pacharanero/house-style](https://github.com/pacharanero/house-style/blob/main/AGENTS.md) - cross-repo standards, especially `docs.md`, `ui.md`, `design.md`, `writing.md` and `ci.md`.

## Core invariants

- Use the terms in `spec/ubiquitous-language.md`: a **talk** is one delivery of a **deck** at one event; every talk has one **talk page**; a **short URL** opens the deck.
- Link and embed Marcus's decks and approved OHTF imports from `slides.marcusbaw.com` (Q25). RCPCH-owned decks and Google Slides stay on their existing hosts. Do not copy web decks into this repository.
- Every talk page follows the layout in `spec/site.md` (Talk pages). Its front matter is the source of truth: never edit the generated year pages, Presentations list or nav by hand; run `s/sync-talks`.
- Every PDF of slides is checked page by page for patient data, identifiable people and third-party material before it is committed (`spec/site.md`, PDFs of decks). Every short URL is checked against the reserved names list there before it is added to `redirects` in `mkdocs.yml`.
- Colour values live only in the token blocks at the top of `docs/stylesheets/extra.css`. Keep every text pair at WCAG 2.2 AA in both the light and dark schemes; `spec/site.md` (Visual identity) records the palette and its contrast ratios. Do not load fonts from a CDN; Oswald is self-hosted and `theme.font` stays `false`.
- Every page under `docs/` appears in `nav:` in `mkdocs.yml`, except blog posts, which the blog plugin lists.
- Publish only material Marcus has the right to publish. Never publish patient-identifiable information, other people's slides or recordings without permission, or the full text of press articles (`spec/site.md`, Rights and privacy).
- Never commit video, audio or other large binaries. Keep committed files under 10 MB.
- Existing marcusbaw.com URLs keep working through `redirects` entries.
- British English, hyphens rather than em dashes, no hard-wrapped Markdown.

## Workflow

- `s/docs` - serve the site locally with live reload and open the browser.
- `s/build` - build into `site/`, exactly as CI does (`s/build --strict` turns warnings into errors).
- `s/check-docs-nav` - fail on pages missing from the nav or nav entries with no page.
- `s/sync-talks` - regenerate the year pages, the Presentations list and the nav from talk front matter (`--check` in CI).
- `s/sync-youtube` - `--fetch` updates the YouTube pages from the channel; plain regenerates them from `data/youtube.yml` (`--check` in CI).
- `s/sync-blog` - regenerate the blog's sidebar list of posts after adding or retitling a post (`--check` in CI).
- `s/import-forum-topic` - import a forum topic as a blog post; then update its row in `spec/forum-migration.md`.
- `s/retire-forum-topic` - dry-run (default) or `--apply` a pointer for migrated forum topics. Never run `--apply` without Marcus's approval of that batch; it changes another site. Legacy soft-deleted topics are read-only in this script (R41).
- `s/new-talk` - create a talk page, register its short URL and sync.
- `s/cv-pdf` - rebuild the PDF CV after editing `docs/cv/index.md` (`--check` in CI; needs `requirements-pdf.txt`).
- `s/linkcheck` - after a build, check internal links and anchors resolve.
- `s/check-size` - enforce the 10 MB per file and 500 MB site budget.
- `s/install-hooks` - opt in to the pre-commit hook in `.githooks/`, which runs the checks below except the build.

See [s/README.md](s/README.md) for options.

First-time setup: `python3 -m venv .venv && ./.venv/bin/pip install -r requirements.txt`.

## Before every commit

```sh
s/check-docs-nav
s/sync-talks --check
s/sync-youtube --check
s/sync-blog --check
s/cv-pdf --check
s/build --strict
.venv/bin/python s/test-discovery.py
s/linkcheck
s/check-size
reuse lint
```

For visual changes, inspect the built site at phone (390x844), tablet (768x1024) and desktop (1440x900) widths, in light and dark schemes, and run an accessibility check (for example axe-core) on the changed pages.

## Git workflow

- Commit each validated, coherent change with a conventional commit message (`feat(presentations):`, `fix(style):`, `docs(spec):`), citing roadmap codes where they apply (`implements R6`).
- `live` is the default branch. Pushing to `live` deploys the public site, so push only when Marcus asks. Direct commits to `live` are fine for this one-person repository; use a branch when a change needs review first.

## Approval required

Ask before pushing, force-pushing, changing GitHub Pages, DNS or repository settings, editing workflow permissions, or any change on bawmedical.co.uk (deleting topics, adding permalinks, editing categories). Do not touch the `_atproto.marcusbaw.com` DNS record, which verifies the `@marcusbaw.com` Bluesky handle.

## Publicity

- Owner: Marcus Baw (personal).
- Channels: Bluesky [@marcusbaw.com](https://bsky.app/profile/marcusbaw.com), Mastodon [@marcusbaw@mastodon.social](https://mastodon.social/@marcusbaw), LinkedIn [marcusbaw](https://www.linkedin.com/in/marcusbaw/), X [@marcus_baw](https://x.com/marcus_baw).

Suggest a post when a milestone lands, such as a new talk page or a migrated section, per [house-style publicity](https://github.com/pacharanero/house-style/blob/main/publicity.md). Never post without approval.
