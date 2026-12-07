# Roadmap

Legend: [x] done, [~] in progress, [ ] not started. A struck-through title marks an item that was dropped or superseded and needs no further work. Codes are stable: never renumber or reuse them. Refer to items by code in commits and instructions (`implements R6`).

Pushing to `live` deploys the public site, so push only when Marcus asks.

## Phase 1 - new site live with the 2026 presentations

- [x] **R1 - Agent instructions.** Add `agent-instructions.md`, with thin `AGENTS.md` and `CLAUDE.md` pointers, per house-style `agents.md`. Cover read-first order (`spec/README.md` first), the validation commands (`s/build`, rendered checks), the rule that pushing to `live` or `main` deploys, and the rule against committing media or third-party material.
- [x] **R2 - Zensical scaffold.** On a working branch, add `mkdocs.yml`, a pinned `requirements.txt`, `docs/`, `docs/CNAME`, `docs/stylesheets/extra.css`, and new `s/docs` (serve) and `s/build`. Leave the Hugo files in place until R12. Add `site/` to `.gitignore`.
- [x] **R3 - Spike: embeds and short URLs.** Prove with the PCHT 2026 deck: (a) an iframe embed of a cross-origin deck (`https://ohtf.github.io/pcht2026/`) inside a Markdown talk page, including the 16:9 frame, fullscreen and keyboard focus; (b) a top-level short URL from the `redirects` plugin that points to an external URL, opened in an ordinary browser. Record the results in `site.md`. (The earlier site-owned deck, template override and `exclude` checks were dropped when Q3 decided the site does not host decks.)
- [x] **R4 - Visual identity.** Implement the Marcus Baw identity from `site.md` (Visual identity): self-hosted Oswald in `fonts.css`, the light and dark token sets in `extra.css` mapped to Zensical's custom palette hooks, and the scheme toggle. Re-check every colour pair in the built site against WCAG 2.2 AA, in both schemes. Q6 is resolved.
- [~] **R5 - Home page.** Theme override without documentation sidebars, intro, photo, recent talks, profile links and organisation links, as `site.md` describes. Built 4 December 2026 with the OHTF headshot; done when Marcus confirms the photo (Q13).
- [x] **R6 - Presentations section.** `/presentations/` index, the 2026 year page, and talk pages for every 2026 talk Marcus has cleared (Q4, Q5). Each page follows the talk page rules in `site.md`. Q4 and Q5 are resolved: on current knowledge the only 2026 talk is the PCHT 2026 PEWS talk.
- [x] **R7 - Short URLs.** One short URL per 2026 talk, checked against the reserved names list, and tested in a browser. Q1 and Q2 are resolved.
- [x] **~~R8 - Site-owned 2026 decks.~~** Dropped: Q3 decided decks stay in their own repos, and the repo-less 2026 decks are either private or undelivered (Q4, Q5).
- [x] **R9 - CV page.** Migrate the forum CV (topic 12) to `docs/cv/index.md` without changing its content. Updates belong to R14.
- [x] **R10 - Blog.** Enable `blog` and `rss`, migrate the two 2023 posts, and add the Hugo redirects listed in `site.md`.
- [x] **R11 - Deploy workflow.** Switch `.github/workflows/pages.yml` from Hugo to Python and Zensical, with action SHAs revalidated. Confirm the deploy artifact contains `CNAME`.
- [x] **R12 - Cutover.** With Marcus's approval: merge to `live`, then remove Hugo, Netlify and StaticCMS files, the vendored Bootstrap, jQuery and Glyphicons, `archetypes/`, `layouts/`, `resources/`, `theme.toml`, and `.hugo_build.lock`. Rewrite the README for the Zensical site. Then verify the definition of done in `site.md` against the live domain, including `www`, HTTPS and the Bluesky handle. Merged, pushed and verified on the live domain on 4 December 2026: HTTPS, the `www` and `http` redirects, the talk page, `/pews`, the Hugo redirects, the RSS feed and the `_atproto` TXT record.
- [x] **R13 - Licensing.** Add `LICENSE`, `REUSE.toml`, SPDX headers on scripts and templates, the `mkdocs.yml` copyright line and a README licensing section, as `site.md` (Licensing) records. Q8 is resolved.

## Phase 2 - growing the archive

- [x] **R14 - CV updates.** Bring the CV up to date with the changes listed in `site.md` (CV), and switch its contact email to `marcus@marcusbaw.com`. Q9 is resolved.
- [x] **~~R15 - Repoint forum CVs.~~** Superseded: the three CV topics are retired and redirected with everything else in R34, and the first R34 batch should be the CV topics.
- [x] **R16 - PDF CV.** `s/cv-pdf` renders `docs/cv/index.md` with WeasyPrint and `design/cv-print.css` (site palette, self-hosted Oswald) into a three-page A4 `docs/cv/marcus-baw-cv.pdf`, linked from the CV page. It records a hash of the CV source so CI fails when the CV changes without the PDF being rebuilt (4 December 2026).
- [x] **R17 - Tags.** Define a small agreed tag vocabulary (`tags_allowed`), add the `/tags/` index, and tag talks and posts. Done 4 December 2026 with 13 tags (`spec/site.md`, Tags); Marcus to review the vocabulary.
- [~] **R18 - Earlier presentations.** Talk pages for 53 earlier talks from 2003 to 2025 (done and live 4 December 2026). 40 show their slides: 26 embedded Reveal.js decks, 2 published Google Slides and 12 PDFs; all 28 web decks also offer a PDF download. Remaining: the Leigh Rotary deck (Q21), the pre-2010 clinical decks (Q26), the missing events and dates (Q20), and recordings (R23).
- [x] **~~R19 - Decade grouping.~~** Dropped 4 December 2026: Marcus chose one folding sidebar item per year instead (`spec/site.md`, Information architecture).
- [x] **R20 - New talk scaffold.** `s/new-talk <year> <slug> --title ... --when ...` creates a talk page with the standard front matter and layout, registers its short URL after checking the reserved names, and runs `s/sync-talks`, which generates the year pages, the Presentations list and the nav from talk front matter.
- [x] **R21 - Projects section.** `/projects/` with 9 current and 12 earlier projects, each with role, links and its talks (4 December 2026), drawn from the CV, the forum (topics 859, 860, 861, 62, 63) and the talks.
- [x] **R22 - Publications section.** `/publications/` with the 2025 *Archives of Disease in Childhood* paper, the 2023 book chapter with Louise Wilson, the 2013 RCGP Patient Online roadmap and the 2004 *JICS* letter, with citations checked against Crossref (4 December 2026).
- [~] **R23 - Recordings.** Host decided: YouTube (Marcus's channel), 4 December 2026. Recordings already public (FCI and ICIC20 in 2020, Essential Apps 2017, HTN Now 2020, Let's Do Digital 2024) are linked from their talk pages. An upload kit for the four local-only recordings (titles, descriptions, tags and checks) is in `.private/recordings/youtube-uploads.md`; Marcus uploads, then each talk page gets its `recording:` URL.
- [~] **R24 - Older writing.** Sources checked 4 December 2026 (`other-writing.md`): Medium and Hashnode are gone and their posts are already on the forum; Open Health Hub holds 139 topics by Marcus, of which 16 are shortlisted for import. Remaining: Marcus picks from the shortlist (Q23), then each is imported with its original date and a link back.
- [x] **R25 - Static snapshots of old decks.** PDF snapshots of all 26 live Reveal.js decks, offered as downloads (4 and 5 December 2026).
- [x] **R35 - Broken files in old deck repos.** Fixed 4 December 2026 in each deck's own repo: `nhos-redhat-leeds-2017.11.14` (restored its NHSbuntu theme from history), `prsb-child-health-gp-perspective` (restored three images from history with alt text, dropped the scanned-document slide, later restored once Marcus confirmed it is safe (Q22), and loaded League Gothic from the Reveal.js CDN) and `2021-hett-dgc-rc3.0-ositowfm` (removed the Reveal.js 3 print stylesheet loader). Left as they are: `hackyourproductivity`, whose dead Google document is one of several live-website demos embedded in a 2016 workshop deck, and `2014-nhsopensource-centiles`, whose missing EMIS screenshot (a file-name case mismatch) was fixed on 5 December 2026 with the usual GP's name blurred (Q24).
- [ ] **R36 - Point talk pages at slides.marcusbaw.com.** As each deck is published from `pacharanero/presentations` (its roadmap R3, R5-R7), change the talk page's `slides:` URL, its "Open slides" button, its iframe `src` and its "Slides source" link to `https://slides.marcusbaw.com/<year>-<slug>/` and `https://github.com/pacharanero/presentations/tree/live/<year>-<slug>`, and update any short URL that points at the old address. Only after the deck is live at the new address. Starts with the pilot, `2015/opensourceistheonlyway`. Q25.
- [x] **R26 - CI checks.** CI runs the nav orphan check, `s/linkcheck` (every internal link, asset and anchor in the built site; external links are deliberately not checked) and `s/check-size` (10 MB per committed file, 500 MB for the site). The first link check found the home page's two buttons broken on the live site (fixed 4 December 2026).
- [~] **R37 - GitHub profile points here.** Trim the profile README in `pacharanero/pacharanero` to a short introduction that links to marcusbaw.com for projects, talks and writing, and set the profile's website field to `https://marcusbaw.com`. Avoids keeping two lists of projects in step (Q11). The profile README was replaced on 6 December 2026. Remaining: the website field, which needs the `user` scope on the gh login or a change in GitHub's settings by Marcus.
- [ ] **R38 - Merge the recipes.** Optional and later. Bring `pacharanero/recipes` into this site at `/recipes/`, replacing the redirect, probably within the personal tab (Q17). Both are Zensical sites, so the pages move as Markdown; check its theme overrides, nav and assets. Old `pacharanero.github.io/recipes/...` addresses need redirects to the new pages before Pages is switched off on that repo, as in the presentations repo's plan.
- [x] **R39 - YouTube.** A YouTube tab with every Everything Digital Health episode, newest first and by topic, generated by `s/sync-youtube` from the channel, with self-hosted thumbnails and click-to-play (6 December 2026, `site.md`, YouTube). The PCHT 2026 talk page links its recording.
- [ ] **R40 - New exports from the presentations workspace.** On 6 December 2026 the workspace gained PDF, pptx/docx and ODF copies of its Google Slides decks, Google Doc and old Word and PowerPoint files (workspace `README.md`, Exports). Review each for the site, applying the usual PDF checks in `site.md` (PDFs of decks) before anything is published. Candidates, by workspace folder:
    - `2021-hett-dgc-rc3-apis` - *HETT 2021 dGC and RC3.0* (26-page PDF). The site folds this folder into the `2021/hett-dgc-rc3-ositowfm` talk page, which shows only the Reveal.js deck; this is the second deck from the same talk.
    - `2018-open-source-pint-of-science` - the Google Slides version of the 2018 Pint of Science talk (PDF already existed, pptx is new). Check whether it differs from the Reveal.js deck on `2018/nhsopensource-at-pint-of-science-nottm`.
    - `1998-public-health-use-of-antidepressants`, `1999-pancreatic-cancer-cohen-prize-report`, `2001-bradycardia` - documents, not decks: a one-page 1998 comment sheet (recovered from an encrypted archive), the 1999 Cohen Prize report and a 2001 bradycardia write-up, now with PDF, docx and odt. Possibly Publications rather than Presentations. Clinical content, so Q26 applies.
    - `2004-salicylate-poisoning-2004` - two 2004 documents, now with PDFs. Q26 applies.
    - `2003-...`, `2004-hand-cleansing...`, `2007-fascia-iliaca...`, `2009-drugs-for-intubation...`, `2009-peak-oil-and-medicine` - gained pptx copies; their PDFs already existed. No change for the site beyond Q26.
    - `_draft-presentations/ClinicalAPI.pptx` - a 2016 draft, now with a 9-page PDF. Find out whether it was delivered before giving it a page.
    - `2021-what-even-is-open-source-and-why-should-i-care` - a one-page Google Doc of talk notes, now with PDF. Probably not for publication; it may identify a 2021 talk worth a page.
    - Not for the site: `2020-fci-...` Teams chat transcript (other people's words), the GitEHR pitch deck (private, Q4), and pptx/odp copies of decks whose PDFs the site already has.

## Phase 3 - taking over from bawmedical.co.uk

The forum topics move by section. Presentations from the forum join their year in R18; projects and publications join R21 and R22.

- [x] **R27 - Forum inventory.** `forum-migration.md` lists all 116 topics with proposed targets. Every row is placed (Q14 and Q15 resolved 6 and 7 December 2026).
- [x] **R28 - Forum importer.** `s/import-forum-topic <id> blog --tag ...` (7 December 2026), tested on a plain post (58), a post with uploaded images (1261) and topics with follow-ups and attachments (80, 1767). It refuses topics with posts by anyone else, downloads uploads through the forum's public short URLs, reports uploads missing from the forum and images without alt text, and converts the Discourse markup found in the blog topics. Press items turned out to need curation rather than import (R31), so the importer stays blog-only.
- [ ] **R29 - Spike: Discourse permalinks.** On one test topic, with Marcus's approval, prove that deleting a topic and adding a permalink redirects `/t/<slug>/<id>`, `/t/<id>`, `/t/<slug>/<id>/<n>` and `/raw/<id>` to an external URL, using `permalink_normalizations` if needed. Record the result in `site.md`.
- [x] **R30 - Forum blog.** 42 posts imported into `docs/blog/posts/` with their original dates and tags (7 December 2026): the 40 `blog` topics plus the WhatsApp essay (1210) and the Observer debunk (880). 829, a quoted copy of 1077, is merged into it (Q15); 875 is not imported, as its text is lost (Q14). The one image missing from the forum (in 83) was restored from Marcus's own copy.
- [x] **R31 - Media section.** `/media/` holds 11 appearances and 20 press items, newest first (7 December 2026): every forum item marked `Media`, plus two press items from the old Jekyll blog. Entries are curated rather than imported, following the press rule in `site.md`: headline, outlet, date, a short attributed quote and an archived copy where the original is at risk. Merged: 822 into the Rewired debate entry, 540 with 843, 428 into 832, 851 into its talk page. Dropped: 821, which does not mention Marcus. 828 became an article on Publications, and the OpenUK honour also went on the CV.
- [x] **R32 - Making and music.** Two tabs (Q17), 7 December 2026. `/making/` shows the four Instructables builds as photo cards linking to the full guides, and Wood Wash, imported in full with `s/import-forum-topic 772 making`. `/music/` lists the two Harrison Rimmer albums Marcus plays guitar on and Cawoodstock, whose website he built.
- [ ] **R33 - Retire script.** `s/retire-forum-topic` using the Discourse API, with the API key read from the environment, never committed. Dry run by default: it lists each topic, re-checks for replies from anyone other than Marcus, and shows the permalink it would create. `--apply` deletes the topic (or closes it and adds the pointer note, if it has outside replies) and creates the permalink.
- [ ] **R34 - Retire forum copies.** In batches approved by Marcus, starting with the CV topics: run R33 for every `migrated` topic, check each old URL in a browser, mark the topic `retired` in `forum-migration.md`, and update the emptied category descriptions.

## House-Style Audit

Audit date: 2026-12-04

Standards reviewed: `AGENTS.md`, `new-repos.md`, `agents.md`, `security.md`, `licensing.md`, `scripts.md`, `repo-presentation.md`, `docs.md`, `specs.md`, `ci.md`, `dependencies.md`, `commits.md`, `ui.md`, `design.md`, `writing.md`, `private-workspace.md` and `publicity.md`.

Strongest compliant patterns: a spec folder with stable `R` and `Q` codes; thin `AGENTS.md` and `CLAUDE.md` pointing at `agent-instructions.md`; Zensical with no MkDocs or Material leftovers; every action SHA-pinned and checked against its latest release; CI running the nav check, a strict build, REUSE and zizmor; Dependabot with cooldown and grouping; full REUSE compliance; self-hosted fonts; axe-core reporting no WCAG 2.2 AA violations on every page in both schemes at phone and desktop widths.

### P1 - Safety, Supply Chain, Release, And CI

- [x] **HS-1 - Protect `live` at the Solo tier.** `live` had no branch protection or ruleset. `ci.md` requires required CI checks and blocks on force-push and deletion, with direct pushes still allowed for a solo maintainer. Done when one ruleset blocks deletion and non-fast-forward pushes on `live` with no bypass, and a second requires the `Site builds`, `REUSE compliance` and `GitHub Actions security` checks with a repository-admin bypass so Marcus can still push directly.
- [x] **HS-2 - Turn on secret scanning and push protection.** Both enabled on 7 December 2026 with Marcus's approval.

### P2 - Workflow And Standards

- [x] **HS-3 - Fix the GitHub repository metadata.** The description still reads "DEPRECATED- old website, now mostly replicated on bawmedical.co.uk", the website field points at bawmedical.co.uk, and there are no topics. `repo-presentation.md` wants the description to match the README one-liner and the docs site linked. Done when the description matches `README.md`, the website is `https://marcusbaw.com/`, and 3-8 topics are set.
- [x] **HS-4 - Enable private vulnerability reporting.** `SECURITY.md` tells reporters to use it, but it is off. Done when the repository's private vulnerability reporting setting is enabled.
- [x] **HS-5 - Delete head branches automatically.** `deleteBranchOnMerge` is `false`. `new-repos.md` step 8 requires it. Done when `gh repo view pacharanero/marcusbaw.com --json deleteBranchOnMerge` returns `true`.
- [ ] **HS-6 - Match the local directory to the repository name.** The working copy is `marcusbaw.com-website` but the repository is `pacharanero/marcusbaw.com`. `new-repos.md` asks for them to match. Done when one is renamed to match the other (renaming the local directory is the cheaper change).

### P3 - Polish And Future Enforcement

- [~] **HS-7 - Set a social preview image.** No custom social preview is set for the repository. `repo-presentation.md` asks for a 1200x630 PNG. GitHub has no API for this, so it is a manual upload under Settings. Done when shared links to the repository show a site-branded card. The 1200x630 image is ready (7 December 2026): `design/social-preview.png`, rendered from `design/social-preview.svg` by `design/render-social-preview.py`. Remaining: Marcus uploads it under the repository's Settings, Social preview.
- [ ] **HS-8 - Choose the brand mark.** `docs/assets/mb-mark.svg` is a placeholder "MB" monogram made without the `designer` companion repository, which was not checked out. `design.md` asks for candidates compared at favicon size and in monochrome, with the chosen vector master and the reason kept. Done when Marcus has picked a mark from compared candidates and the reason is recorded in `spec/site.md`.
- [x] **HS-9 - Add opt-in local hooks.** There is no `.githooks/` or `s/install-hooks`. `scripts.md` and `ci.md` encourage a pre-commit hook running the same fast checks as CI. Done when `s/install-hooks` sets `core.hooksPath=.githooks` and the pre-commit hook runs `s/check-docs-nav` and `reuse lint`.

Deliberate exceptions, recorded so later audits do not reopen them:

- The default branch is `live`, not `main` (`spec/site.md`, Stack).
- Code, templates and styles are CC-BY-SA-4.0 rather than a separate software licence (`spec/site.md`, Licensing).
- The deploy workflow keeps its existing name, `pages.yml`, as `docs.md` allows.
- No `CONTRIBUTING.md`, code of conduct or issue templates: this is a personal site that does not seek contributions.
- No `repo_url` header link: the footer links to the source instead, so the personal site does not look like project documentation.
- Link checking and the size budget check are tracked as R26, not as audit items.

Not applicable: `rust-cli.md`, `testing.md`, `distribution.md`, `library-extraction.md`, `mcp.md`, `tauri-gui.md`, `skills.md`, `clinical-safety.md` (the site has no clinical logic), and `presentations.md` for this repository itself (decks live in their own repositories).
