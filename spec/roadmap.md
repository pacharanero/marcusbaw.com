# Roadmap

Legend: [x] done, [~] in progress, [ ] not started. Codes are stable: never renumber or reuse them. Refer to items by code in commits and instructions (`implements R6`).

Pushing to `live` deploys the public site, so push only when Marcus asks.

## Phase 1 - new site live with the 2026 presentations

- [x] **R1 - Agent instructions.** Add `agent-instructions.md`, with thin `AGENTS.md` and `CLAUDE.md` pointers, per house-style `agents.md`. Cover read-first order (`spec/README.md` first), the validation commands (`s/build`, rendered checks), the rule that pushing to `live` or `main` deploys, and the rule against committing media or third-party material.
- [x] **R2 - Zensical scaffold.** On a working branch, add `mkdocs.yml`, a pinned `requirements.txt`, `docs/`, `docs/CNAME`, `docs/stylesheets/extra.css`, and new `s/serve` and `s/build`. Leave the Hugo files in place until R12. Add `site/` to `.gitignore`.
- [x] **R3 - Spike: embeds and short URLs.** Prove with the PCHT 2026 deck: (a) an iframe embed of a cross-origin deck (`https://ohtf.github.io/pcht2026/`) inside a Markdown talk page, including the 16:9 frame, fullscreen and keyboard focus; (b) a top-level short URL from the `redirects` plugin that points to an external URL, opened in an ordinary browser. Record the results in `site.md`. (The earlier site-owned deck, template override and `exclude` checks were dropped when Q3 decided the site does not host decks.)
- [x] **R4 - Visual identity.** Implement the Marcus Baw identity from `site.md` (Visual identity): self-hosted Oswald in `fonts.css`, the light and dark token sets in `extra.css` mapped to Zensical's custom palette hooks, and the scheme toggle. Re-check every colour pair in the built site against WCAG 2.2 AA, in both schemes. Q6 is resolved.
- [~] **R5 - Home page.** Theme override without documentation sidebars, intro, photo, recent talks, profile links and organisation links, as `site.md` describes. Built 4 December 2026 with the OHTF headshot; done when Marcus confirms the photo (Q13).
- [x] **R6 - Presentations section.** `/presentations/` index, the 2026 year page, and talk pages for every 2026 talk Marcus has cleared (Q4, Q5). Each page follows the talk page rules in `site.md`. Q4 and Q5 are resolved: on current knowledge the only 2026 talk is the PCHT 2026 PEWS talk.
- [x] **R7 - Short URLs.** One short URL per 2026 talk, checked against the reserved names list, and tested in a browser. Q1 and Q2 are resolved.
- [ ] **R8 - Site-owned 2026 decks.** Dropped: Q3 decided decks stay in their own repos, and the repo-less 2026 decks are either private or undelivered (Q4, Q5).
- [x] **R9 - CV page.** Migrate the forum CV (topic 12) to `docs/cv/index.md` without changing its content. Updates belong to R14.
- [x] **R10 - Blog.** Enable `blog` and `rss`, migrate the two 2023 posts, and add the Hugo redirects listed in `site.md`.
- [~] **R11 - Deploy workflow.** Switch `.github/workflows/pages.yml` from Hugo to Python and Zensical, with action SHAs revalidated. Confirm the deploy artifact contains `CNAME`.
- [~] **R12 - Cutover.** With Marcus's approval: merge to `live`, then remove Hugo, Netlify and StaticCMS files, the vendored Bootstrap, jQuery and Glyphicons, `archetypes/`, `layouts/`, `resources/`, `theme.toml`, and `.hugo_build.lock`. Rewrite the README for the Zensical site. Then verify the definition of done in `site.md` against the live domain, including `www`, HTTPS and the Bluesky handle. Merged and pushed 4 December 2026; done once the live checks pass.
- [x] **R13 - Licensing.** Add `LICENSE`, `REUSE.toml`, SPDX headers on scripts and templates, the `mkdocs.yml` copyright line and a README licensing section, as `site.md` (Licensing) records. Q8 is resolved.

## Phase 2 - growing the archive

- [ ] **R14 - CV updates.** Bring the CV up to date with the changes listed in `site.md` (CV), and switch its contact email to `marcus@marcusbaw.com`. Q9 is resolved.
- [ ] **R15 - Repoint forum CVs.** Superseded: the three CV topics are retired and redirected with everything else in R34, and the first R34 batch should be the CV topics.
- [ ] **R16 - PDF CV.** Produce a downloadable PDF from the CV page with WeasyPrint or a print stylesheet.
- [ ] **R17 - Tags.** Define a small agreed tag vocabulary (`tags_allowed`), add the `/tags/` index, and tag talks and posts.
- [ ] **R18 - Earlier presentations, year by year.** Start with 2025 and work backwards. For each year: inventory the talks, check rights and patient data, write talk pages, export PDFs for pptx and odp decks (home decided by Q19), link recordings, and add short URLs only for talks that need them. Each year is a separate commit.
- [ ] **R19 - Decade grouping.** Once the Presentations sidebar holds more than about eight years, group the years into decades.
- [ ] **R20 - New talk scaffold.** Add `s/new-talk <year> <slug>` to create a talk page with the standard layout and register its short URL.
- [ ] **R21 - Projects section.** Includes the forum project items in `forum-migration.md` (for example the Epilepsy12 audit engine, the RCGP COVID response forum, Leigh Hackspace).
- [ ] **R22 - Publications section.** Start with the 2025 *Archives of Disease in Childhood* paper and the 2004 JICS letter, both from the forum.
- [ ] **R23 - Recordings.** Choose the host for recordings (Internet Archive, YouTube or Vimeo), upload the existing recordings that Marcus owns, and embed them from talk and appearance pages.
- [ ] **R24 - Older writing.** Import selected posts from forums other than bawmedical.co.uk (whose blog moves in full in R30) with their original dates and a link to the original.
- [ ] **R25 - Static snapshots of old decks.** Export a PDF of each old Reveal.js deck with DeckTape as a fallback against CDN or embedded-content rot.
- [ ] **R26 - CI checks.** Add link checking, a nav orphan check, and a check that the built site and individual files stay within the size budget in `site.md`.

## Phase 3 - taking over from bawmedical.co.uk

The forum topics move by section. Presentations from the forum join their year in R18; projects and publications join R21 and R22.

- [~] **R27 - Forum inventory.** `forum-migration.md` lists all 116 topics with proposed targets. Remaining: Marcus confirms the `Check` rows and duplicates (Q14, Q15).
- [ ] **R28 - Forum importer.** `s/import-forum-topic <id> <target>`, as `site.md` describes. Test it on one topic of each kind: a plain blog post, a post with uploaded images, a topic with follow-ups, and a press item that is mostly a onebox.
- [ ] **R29 - Spike: Discourse permalinks.** On one test topic, with Marcus's approval, prove that deleting a topic and adding a permalink redirects `/t/<slug>/<id>`, `/t/<id>`, `/t/<slug>/<id>/<n>` and `/raw/<id>` to an external URL, using `permalink_normalizations` if needed. Record the result in `site.md`.
- [ ] **R30 - Forum blog.** Import the 40 `blog` topics into `docs/blog/posts/` with their original dates.
- [~] **R31 - Media section.** `/media/` with appearances and press, newest first, built from the forum items marked `Media` in `forum-migration.md`. Started 4 December 2026 with the February 2026 *Digital Health Unplugged* appearance (topic 1439). Appearances link or embed their recording; press items follow the press rule in `site.md`.
- [ ] **R32 - Making and music.** `/making/` and `/music/` from the forum items marked `Making` and `Music`.
- [ ] **R33 - Retire script.** `s/retire-forum-topic` using the Discourse API, with the API key read from the environment, never committed. Dry run by default: it lists each topic, re-checks for replies from anyone other than Marcus, and shows the permalink it would create. `--apply` deletes the topic (or closes it and adds the pointer note, if it has outside replies) and creates the permalink.
- [ ] **R34 - Retire forum copies.** In batches approved by Marcus, starting with the CV topics: run R33 for every `migrated` topic, check each old URL in a browser, mark the topic `retired` in `forum-migration.md`, and update the emptied category descriptions.
