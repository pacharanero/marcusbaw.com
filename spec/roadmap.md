# Roadmap

Legend: [x] done, [~] in progress, [ ] not started. Codes are stable: never renumber or reuse them. Refer to items by code in commits and instructions (`implements R6`).

Work on a branch until R12. Pushing to `live` or `main` deploys the public site, so push only when Marcus asks.

## Phase 1 - new site live with the 2026 presentations

- [ ] **R1 - Agent instructions.** Add `agent-instructions.md`, with thin `AGENTS.md` and `CLAUDE.md` pointers, per house-style `agents.md`. Cover read-first order (`spec/README.md` first), the validation commands (`s/build`, rendered checks), the rule that pushing to `live` or `main` deploys, and the rule against committing media or third-party material.
- [ ] **R2 - Zensical scaffold.** On a working branch, add `mkdocs.yml`, a pinned `requirements.txt`, `docs/`, `docs/CNAME`, `docs/stylesheets/extra.css`, and new `s/serve` and `s/build`. Leave the Hugo files in place until R12. Add `site/` to `.gitignore`.
- [ ] **R3 - Spike: decks, embeds and templates.** Prove with one real deck of each kind: (a) a site-owned HTML deck with assets copied verbatim into `site/` and served at `/presentations/2026/<slug>/slides/`; (b) an iframe embed of a cross-origin deck (`https://ohtf.github.io/pcht2026/`), including fullscreen and keyboard focus; (c) a top-level short URL from the `redirects` plugin that points to an external URL; (d) talk front matter rendered by a theme override, or by macros if overrides cannot do it; (e) whether the `exclude` plugin makes keeping decks inside `docs/` safe. Record the results in `site.md`.
- [ ] **R4 - Visual identity.** Implement the Oswald and Solarized-derived identity in `extra.css` and check contrast against WCAG 2.2 AA. Depends on Q6.
- [ ] **R5 - Home page.** Theme override without documentation sidebars, intro, photo, recent talks and profile links, as `site.md` describes. Depends on Q7 and Q13.
- [ ] **R6 - Presentations section.** `/presentations/` index, the 2026 year page, and talk pages for every 2026 talk Marcus has cleared (Q4, Q5). Each page follows the talk front matter and content rules in `site.md`.
- [ ] **R7 - Short URLs.** One short URL per 2026 talk, checked against the reserved names list, and tested in a browser. Depends on Q1 and Q2.
- [ ] **R8 - Site-owned 2026 decks.** Import each repo-less 2026 deck that has been cleared into `decks/2026/<slug>/`: pin the Reveal.js CDN version, drop tooling and `node_modules`, and add a final slide linking to the talk page. Depends on Q3.
- [ ] **R9 - CV page.** Migrate the forum CV (topic 12) to `docs/cv/index.md` without changing its content. Updates belong to R14.
- [ ] **R10 - Blog.** Enable `blog` and `rss`, migrate the two 2023 posts, and add the Hugo redirects listed in `site.md`.
- [ ] **R11 - Deploy workflow.** Switch `.github/workflows/pages.yml` from Hugo to Python and Zensical, with action SHAs revalidated. Confirm the deploy artifact contains `CNAME` and the copied decks.
- [ ] **R12 - Cutover.** With Marcus's approval: merge to `live`, then remove Hugo, Netlify and StaticCMS files, the vendored Bootstrap, jQuery and Glyphicons, `archetypes/`, `layouts/`, `resources/`, `theme.toml`, and `.hugo_build.lock`. Rewrite the README for the Zensical site. Then verify the definition of done in `site.md` against the live domain, including `www`, HTTPS and the Bluesky handle.
- [ ] **R13 - Licensing.** Add `LICENSE`, `REUSE.toml`, SPDX headers on scripts and templates, the `mkdocs.yml` copyright line and a README licensing section. Depends on Q8.

## Phase 2 - growing the archive

- [ ] **R14 - CV updates.** Bring the CV up to date with activity since September 2026. Needs Marcus's input (Q9).
- [ ] **R15 - Repoint forum CVs.** Edit the three CV topics on bawmedical.co.uk so they point at `marcusbaw.com/cv/`. This is a public change on another site; Marcus approves the wording first.
- [ ] **R16 - PDF CV.** Produce a downloadable PDF from the CV page with WeasyPrint or a print stylesheet.
- [ ] **R17 - Tags.** Define a small agreed tag vocabulary (`tags_allowed`), add the `/tags/` index, and tag talks and posts.
- [ ] **R18 - Earlier presentations, year by year.** Start with 2025 and work backwards. For each year: inventory the talks, check rights and patient data, write talk pages, export PDFs for pptx and odp decks, link recordings, and add short URLs only for talks that need them. Each year is a separate commit.
- [ ] **R19 - Decade grouping.** Once the Presentations sidebar holds more than about eight years, group the years into decades.
- [ ] **R20 - New talk scaffold.** Add `s/new-talk <year> <slug>` to create a talk page with the standard front matter and register its short URL.
- [ ] **R21 - Projects section.**
- [ ] **R22 - Publications section.** Start with the 2025 *Archives of Disease in Childhood* paper.
- [ ] **R23 - Media section.** Choose the host for recordings (Internet Archive, YouTube or Vimeo), upload the existing recordings that Marcus owns, and embed them from talk pages.
- [ ] **R24 - Older writing.** Import selected posts from bawmedical.co.uk and elsewhere into the blog with their original dates and a link to the original.
- [ ] **R25 - Static snapshots of old decks.** Export a PDF of each old Reveal.js deck with DeckTape as a fallback against CDN or embedded-content rot.
- [ ] **R26 - CI checks.** Add link checking, a nav orphan check, and a check that the built site and individual files stay within the size budget in `site.md`.
