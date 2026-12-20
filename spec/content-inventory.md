# Content inventory

What exists today and where it lives. The 2026 rows were checked on 4 December 2026. Update this file as content is migrated.

## Current marcusbaw.com (Hugo)

| Item | Path | Action |
| --- | --- | --- |
| Palantir FDP Debate @ Rewired, 2023-09-21 | `content/_posts/blog/palantir-fdp-debate-rewired.md` | Migrate to blog (R10) |
| FDP Palantir Debate Part 2, 2023-09-20 | `content/_posts/blog/fdp-palantir-debate-part-2.md` | Migrate to blog (R10) |
| Sample post, test post | `content/_posts/blog/sample-post.md`, `content/posts/test-post/` | Drop |
| About page ("Here's a bit about me.") | `content/about/index.md` | Drop; redirect to `/` |
| Site description and bio | `config.toml` `[params]` | Superseded by the CV profile |
| Social links: GitHub, LinkedIn, Twitter, Mastodon | `config.toml` `[params.social]` | Review in Q7 |
| Background images | `static/img/` | Drop unless Marcus wants one kept |

## CV

| Source | Status |
| --- | --- |
| <https://bawmedical.co.uk/t/dr-marcus-baw-cv-2026/12> (raw: <https://bawmedical.co.uk/raw/12>) | Current consolidated CV, updated September 2026. Migrate (R9). |
| <https://bawmedical.co.uk/t/clinical-medicine-cv/703> | Already points to topic 12. Retire and redirect to `/cv/` (R34). |
| <https://bawmedical.co.uk/t/software-developer-sysadmin-and-health-technology-cv/69> | Already points to topic 12. Retire and redirect to `/cv/` (R34). |

## bawmedical.co.uk

The forum's `cv` (3 topics), `blog` (40) and `marcus-baw` (73) categories move here in full. Every topic is listed, with its proposed target section and migration state, in [forum-migration.md](forum-migration.md). The `services` category (Contact, List of Baw Medical Discourses, Discourse Forums as a Service) is Baw Medical business and stays on the forum.

Marcus's local `~/code/blog/published/` holds Markdown exports of 31 of the forum blog posts. The forum's `/raw/<id>` output stays the import source, because it is complete and current, but the local copies are useful for comparison. One local file, `pyenv-setup-on-linux-and-initial-virtualenv-creation.md`, matches no topic in the `blog` category; find out whether it was published elsewhere or unlisted before deciding whether it moves.

## 2026 talks

The source material is in the presentations workspace, Marcus's local cloud-synced folder of decks. Its path contains a personal email address, so it is not recorded here; ask Marcus for it.

| Workspace folder | Talk | Date | Event | Format | Current home | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `2026-digital-pews-pcht2026` | Open Source Is The ONLY Way You'll Get Digital PEWS Charts Everywhere! | 2026-12-03 | RCPCH Paediatric Clinical Health Technology conference (PCHT 2026), Sheffield | Marp | <https://slides.marcusbaw.com/2026-digital-pews-pcht2026/> | Imported from `ohtf/pcht2026`; [OHTF copy](https://ohtf.github.io/pcht2026/) stays online. PDF exists. Chart is pre-alpha; data synthetic. |
| `2026-gitehr` | GitEHR pitch deck | 2026, unknown | Not a talk at a public event | Reveal.js, unpinned CDN, rebuilt from the original PDF; original in Google Slides | Local only, no repo | Not public (Q4). Not on the site. |
| `2026-presentations/2026.02.24-nhs-data-centres.html` | NHS data centres | 2026-02-24 | Unknown | Single-file Reveal.js 5 | Local only, no repo | Never delivered (Q5), so not a talk. Not on the site. |
| `2026-sct-walkthrough` | sct - SNOMED CT walkthrough | 2026, folder dated June | Unknown | Reveal.js 5.1.0 with Chart.js | Local only, no repo | Never delivered (Q5), so not a talk. Not on the site. |
| `2026-digital-preservation-in-healthcare` | Digital preservation in healthcare | Not delivered? | Possibly Digital Health Rewired or HETT | Reveal.js stub; title still "TITLE" | Deck repo `pacharanero/digital-preservation-in-healthcare`, Pages not published | Not delivered (Q4, Q5). Not on the site. |

## Earlier presentations

- The presentations workspace holds about 70 folders from 1998 to 2025. Its `presentations.md` indexes 31 Reveal.js decks, and `non-reveal-presentations.md` lists the pptx, odp, PDF and video-only talks.
- Many Reveal.js decks already have deck repos under `pacharanero`, some with live Pages URLs (for example <https://pacharanero.github.io/2025-lets-talk-digital-clinical-safety/>).
- About 2.4 GB of the workspace is video, and several files exceed GitHub's 100 MB limit. None of it is committed (see Media and size budget in `site.md`).
- `2025-child-health-tech-conference-cht2025-presentation-slides` contains other speakers' slides and recordings. Check rights before publishing anything from it.
- Migrated on 4 December 2026 (R18): 53 talk pages from 2003 to 2025. Two pairs of folders were one talk each (`2016-hackyourproductivity` and `2016-productivity-workshop`; `2021-hett-dgc-rc3.0-apis` and `2021-hett-dgc-rc3.0-ositowfm`), as were the 2017 "Why are health apps so hard?" deck and its recording, and the two 2018 Pint of Science folders. Left out: four pieces of written work that were not talks (1998, 1999, 2001, 2004 salicylate; see `site.md`, Rights and privacy) and five folders whose status is unclear (Q20).
- The CHT 2025 folder holds other speakers' slides and recordings, which stay out. Marcus's own talk there has its own deck repo, `pacharanero/2025-rcpch-incubator-child-health-tech-conference`, which is embedded.

### Export review (R40, 20 December 2026)

The 6 December exports yielded one additional deck for an existing talk. The [HETT 2021 talk page](https://marcusbaw.com/presentations/2021/hett-dgc-rc3-ositowfm/) links to a 22-slide copy of `2021-hett-dgc-rc3-apis`. It omits slides 17 (paper charts with entries), 21 and 22 (clinical screenshots, one naming a GP) and 26 (link to the unedited deck). The two-slide Pint of Science export adds only an alternate title and an argument already on page 72 of the published snapshot.

The early decks still need full clearance under [Rights and privacy](site.md#rights-and-privacy) before publication through the presentations repository (Q26). Text and thumbnail screening found:

- **2003 carbon monoxide poisoning:** case history on slide 3 and photographs.
- **2004 hand-cleansing:** journal figures and tables on slides 7, 8, 11 and 17.
- **2007 fascia iliaca block:** joint authorship, third-party diagrams and a radiograph on slide 10.
- **2009 neonatal intubation:** historical drug doses, diagrams, a device photograph and a table. Check clinical context and reuse rights.
- **2009 peak oil:** the 24- and 34-slide versions share charts of uncertain provenance. Confirm which version was delivered.

The 2016 `ClinicalAPI` draft (*Where’s my Awesome Health App Ecosystem?*) has four heading-only slides and a blank final slide. The 2021 *What even is open source and why should I care?* outline gives no event or date. Neither has a confirmed delivery. Keep the 2020 FCI Teams chat and private GitEHR pitch deck out of the site.

## Other sources for later sections

- Publications: the 2025 *Archives of Disease in Childhood* paper on the RCPCH Incubator (<https://doi.org/10.1136/archdischild-2025-329017>), plus older work from the 1998-2009 clinical talks.
- Projects: those named in the CV, including Digital Growth Charts, `sct`, `greenbook`, `nhs-number`, `SAFETY.md`, Digital PEWS and GitEHR.
- Writing: the forum `blog` category moves in full (R30). Posts on other forums are imported selectively (R24).
