# marcusbaw.com

Marcus Baw's personal website: CV, presentations, media appearances and blog, at <https://marcusbaw.com/>.

[![ci](https://github.com/pacharanero/marcusbaw.com/actions/workflows/ci.yml/badge.svg)](https://github.com/pacharanero/marcusbaw.com/actions/workflows/ci.yml)
[![pages](https://github.com/pacharanero/marcusbaw.com/actions/workflows/pages.yml/badge.svg)](https://github.com/pacharanero/marcusbaw.com/actions/workflows/pages.yml)
[![Licence: CC BY-SA 4.0](https://img.shields.io/badge/Licence-CC_BY--SA_4.0-lightgrey.svg)](LICENSE)

![The marcusbaw.com home page: a portrait photo of Marcus Baw beside his name, role and links to his presentations and CV, on an olive and beige page.](img/home-page.webp)

## Quick start

Prerequisites: Python 3.11 or later, and Git.

```sh
git clone https://github.com/pacharanero/marcusbaw.com.git
cd marcusbaw.com
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
s/docs
```

`s/docs` serves the site with live reload on the first free port from 8000 and opens it in your browser.

## What it is

A [Zensical](https://zensical.org/) site that is the canonical home for Marcus's personal content. It replaces the 2023 Hugo site, and over time takes over the personal archive now on the [Baw Medical forum](https://bawmedical.co.uk/). Marcus's slide decks are hosted at [slides.marcusbaw.com](https://slides.marcusbaw.com/). The talk pages embed decks where available, and current talks have short URLs such as [`marcusbaw.com/pews`](https://marcusbaw.com/pews).

The design and the plan are in [spec/](spec/README.md).

## Layout

- `docs/` - site content in Markdown, plus `assets/` (photo, logo, self-hosted Oswald font) and `stylesheets/` (brand tokens and styles).
- `overrides/` - theme overrides: the home page template and social preview tags.
- `mkdocs.yml` - Zensical configuration, navigation, and redirects for short URLs and old Hugo URLs.
- `s/` - scripts for serving, building, checking and generating the site; see [s/README.md](s/README.md).
- `design/` - sources for generated designs: the PDF CV's print stylesheet and the repository's social preview image.
- `spec/` - specification, roadmap, open questions and the forum migration inventory.

## Checks and deployment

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

CI (`.github/workflows/ci.yml`) runs these checks, REUSE compliance and [zizmor](https://zizmor.sh/) on every push and pull request. `.github/workflows/pages.yml` builds and deploys the site to GitHub Pages on pushes to `live`. The custom domain is `marcusbaw.com`; GitHub redirects `www` to it. The `_atproto.marcusbaw.com` DNS TXT record verifies the [`@marcusbaw.com`](https://bsky.app/profile/marcusbaw.com) Bluesky handle and must be kept.

## Contributing

This is a personal site, so outside contributions are not expected, but corrections are welcome as issues. Agents should start at [agent-instructions.md](agent-instructions.md). Report security problems as described in [SECURITY.md](SECURITY.md).

## Licence

Everything in this repository, including content, templates, styles and scripts, is licensed [CC BY-SA 4.0](LICENSE), copyright Marcus Baw. The self-hosted Oswald font is by The Oswald Project Authors under the [SIL Open Font License 1.1](docs/assets/fonts/oswald/OFL.txt). Talk pages embed decks from other repositories, which keep their own licences.
