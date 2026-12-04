# Queries

Open questions that need Marcus's decision. Each has a recommendation an agent may proceed with only after Marcus confirms it. When a query is answered, write the decision into `site.md` and mark the query resolved here. Codes are never reused.

## Open

- **Q10 - Typos in the 2023 posts.** The Palantir post has typos ("irregulr", "lewith"). Fix them or keep the text as originally published? The post also stops mid-sentence ("...a life-sized cardboard cutout of Louis Mosley (Palantir's UK CEO)"), exactly as it did on the Hugo site. R10 migrated both posts unchanged. Recommendation: fix obvious typos, finish or trim the last sentence, and say so in the commit.
- **Q11 - User-site custom domain.** Revisit the rejected option in `site.md` of making this repo the `pacharanero` user site so every deck repo appears at `marcusbaw.com/<repo>/`? Recommendation: no, for the reasons given there. Recorded so the option is not rediscovered and adopted by accident.
- **Q13 - Photo.** Which photo should the home page use? The first release uses the black and white headshot from the OHTF Advisers page, which also serves as the social preview image. Recommendation: keep it unless Marcus prefers another; swapping is one file.
- **Q14 - Forum items marked `Check`.** Nineteen rows in `forum-migration.md` need Marcus's knowledge to place: whether an item was a talk with a deck or an appearance without one (for example 196 "Royal Colleges 3.0", 844, 848), whether an article was Marcus's own or someone else's (828, 849, 880, 875), what *A Modern Guide To Networks* (795) is, whether roles such as the 2013 JGPITC SNOMED CT group (62, 63, 65) deserve project pages or only CV lines, and whether to keep the EFF membership post (700). Recommendation: the importer shows each topic's text and Marcus decides row by row; until then, follow the proposed target. Blocks those rows in R30-R32.
- **Q15 - Duplicates.** Likely pairs: 829 and blog 1077 (same title, same date); 428 and 832 (HTN clinicians-who-code interview, a day apart); 51 and 85 (2016 and 2017 versions of the Reveal.js post); 196 and 203 (Royal Colleges 3.0 talk and blog post); 820 and 871 (BCS PHCSG 2023). Recommendation: merge true duplicates into one page and redirect both topics to it (829 into 1077; 428 and 832 if they are the same interview); keep revised or related pairs as separate pages that link to each other (51 and 85; 196 and 203). Blocks those rows.
- **Q16 - Media tab.** One `Media` tab with Appearances and Press sections, or two tabs? Recommendation: one tab, because neither is large enough alone to justify a top-level tab, and eight tabs is already the limit for a phone menu. The first release follows the recommendation.
- **Q17 - Making and music tab.** One tab holding both sections, or two tabs, and what label? Recommendation: one tab labelled "Making and music", last in the nav. Blocks R32.
- **Q18 - Who runs the retire script.** The Discourse API key for bawmedical.co.uk gives admin rights. Recommendation: Marcus runs `s/retire-forum-topic --apply` himself after reviewing the agent's dry run, so the key never enters an agent session. Blocks R33 and R34.
- **Q19 - Where PDFs of old decks live.** Old pptx and odp decks have no web home. Options: one deck repo per talk holding the PDF (consistent with Q3), one shared `pacharanero/old-decks` repo, or committed here under the talk's year as the one exception to "the site does not host decks". Recommendation: here, next to the talk page, because a PDF is a static document rather than a deck project, and dozens of single-file repos would be noise. Blocks the PDF step of R18.

## Resolved

- **Q6 - Visual identity.** Resolved 4 December 2026: the site gets its own Marcus Baw identity, not the Solarized deck theme, and must look different from the OHTF site. Dusty earth tones with olive leading, plus aubergine, brown and burnt orange on beige; Oswald headings with a plain sans body; light and dark schemes following the system. Decks stay Solarized. Recorded in `site.md` under Visual identity.

- **Q1 - Short URL form.** Resolved 4 December 2026: `marcusbaw.com/<short>`, checked against the reserved names list in `site.md`.
- **Q2 - Short URL target.** Resolved 4 December 2026 by Marcus's Q3 answer ("a short URL link to them"): a short URL opens the deck. The talk page is the site's index entry for the talk and links to the same deck.
- **Q3 - Where decks live.** Resolved 4 December 2026: decks stay where Marcus made them, in their own deck repos; the site links to them with short URLs and indexes them on talk pages. The site does not host decks, so R8 is dropped.
- **Q4 - Which 2026 talks are public?** Resolved 4 December 2026: the GitEHR pitch deck is not public. The digital preservation deck stays out because it was not delivered.
- **Q5 - Missing talk details.** Resolved 4 December 2026: the NHS data centres and `sct` walkthrough decks were never delivered, so they are not talks and have no talk pages.
- **Q8 - Copyright holder and licence.** Resolved 4 December 2026: holder `Marcus Baw`; CC-BY-SA-4.0 for the whole repository, recorded in `site.md` under Licensing.
- **Q9 - CV details.** Resolved 4 December 2026: keep the GMC and IMC numbers; contact email `marcus@marcusbaw.com`; the post-September 2026 changes are listed in `site.md` under CV.
- **Q7 (first part) - Profile links.** Resolved 4 December 2026: GitHub, LinkedIn, Bluesky, Mastodon (now on `mastodon.social`) and X, plus organisation links to OHTF, Koloki and Baw Medical. The handles still to confirm stay open as Q7.
- **Q7 - Profile links.** Resolved 4 December 2026: Mastodon is `@marcusbaw@mastodon.social` and X stays `@marcus_baw`. Recorded in `site.md` under Home page.
- **Q12 - Cutover timing.** Resolved 4 December 2026: Marcus asked for the new site to be published as soon as it was ready, so the Zensical site replaced the Hugo site on `live` the same day.
