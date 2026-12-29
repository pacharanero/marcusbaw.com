# `s/`

The `s/` directory holds the scripts for the repeated jobs on this site. Each starts with a comment explaining it. Most are Bash; the ones that parse YAML, JSON, HTML or Markdown (`sync-talks`, `sync-youtube`, `sync-blog`, `import-forum-topic`, `retire-forum-topic`, `new-talk`, `cv-pdf`, `linkcheck`) are Python and use the `.venv` that `requirements.txt` sets up.

## `s/docs`

Serve the site with live reload on the first free port from 8000, and open it in the browser.

- `s/docs`
- `s/docs --no-open` - serve without opening a browser

## `s/build`

Build the site into `site/`, as CI does. `s/discovery.py` runs after Zensical and writes the search metadata, sitemap dates, robots file, Markdown alternates, `llms.txt` and `content.json`. Use this build to inspect these files. The live-reload server runs Zensical alone.

- `s/build --strict` - fail on warnings, as CI does

## `s/search-performance`

1. Check the existing property in [Google Search Console](https://search.google.com/search-console/) and [Bing Webmaster Tools](https://www.bing.com/webmasters/). Use the verified `https://marcusbaw.com/` property or Google's `sc-domain:marcusbaw.com`. Import from Search Console into Bing only with the owner's consent. Obtain approval before DNS changes.
2. Submit `https://marcusbaw.com/sitemap.xml` in each console and inspect its processing status and indexed pages. The script's optional `--submit` does the submission with write access. By default it is read-only.
3. For API reports, supply short-lived [Google](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing) and [Bing](https://learn.microsoft.com/en-us/bingwebmaster/oauth2) OAuth tokens via `GSC_ACCESS_TOKEN` and `BING_WEBMASTER_ACCESS_TOKEN` from a secure environment. Use `webmasters.readonly` and `Webmaster.read` for reporting. Never put tokens in Git, command arguments or reports.
4. Run `s/search-performance` or select `--provider google` or `--provider bing`. Save successful reports under `.private/` if needed. The JSON contains sitemap status and daily aggregates summed over adjacent 28-day periods, ending four days ago unless `--end YYYY-MM-DD` is supplied. A null sitemap means it was absent from the returned list. Check `days_reported` before comparing periods. Missing data is not a zero. Compare each provider with its own history because their coverage differs.

Run `.venv/bin/python s/test-discovery.py` after a strict build to validate the public files and test monitoring against local fixtures. CI needs no search credentials.

## `s/check-docs-nav`

Fail if a page under `docs/` is missing from the nav, or the nav names a page that does not exist. Blog posts are exempt.

## `s/sync-talks`

Regenerate the year pages, the Presentations list and the Presentations nav from talk pages' front matter.

- `s/sync-talks` - rewrite them
- `s/sync-talks --check` - fail if they are out of date (CI and the pre-commit hook)

For a talk with public slides, add [selected slide text](../spec/site.md#searchable-slide-text-r49) to the talk page. To inspect a cleared PDF locally, run `pdftotext -f 6 -l 6 docs/presentations/2025/lets-talk-digital-clinical-safety.pdf -` (Poppler). Replace both numbers with the PDF page you want. Compare against the visible slide before adding a line such as `- [PDF p. 6](lets-talk-digital-clinical-safety.pdf#page=6): DCB0129 and DCB0160 (HSCA 2012)` under `## Slide text`. Recheck page links whenever a deck changes. After `s/build --strict`, run `.venv/bin/python s/test-discovery.py` to verify search and Markdown.

## `s/timeline.py`

Both `s/sync-blog` and `s/sync-talks` regenerate `docs/timeline.md`. Run either after editing milestones in `data/timeline.yml`. Commit the generated page with the change. Both commands check it with `--check`.

## `s/sync-youtube`

Keep the YouTube pages (`docs/youtube/`) in step with the Everything Digital Health channel.

- `s/sync-youtube --fetch` - read the channel with yt-dlp (needs `uv`), update `data/youtube.yml`, download new thumbnails and regenerate the pages; run after publishing episodes or changing playlists
- `s/sync-youtube` - regenerate the pages from `data/youtube.yml`
- `s/sync-youtube --check` - fail if the pages are out of date (CI and the pre-commit hook)

## `s/sync-blog`

Regenerate the Blog section of the nav, which lists every post by title, newest first. A post's sidebar title is its `nav_title`, else its heading.

- `s/sync-blog --check` - fail if the nav is out of date (CI and the pre-commit hook)

## `s/import-forum-topic`

Import a Baw Medical forum topic as a page (spec/site.md, Moving a topic). Only the `blog` target exists so far.

- `s/import-forum-topic 1767 blog --tag productivity` - writes `docs/blog/posts/<slug>.md` and its images
- `--force` overwrites an existing page; `--slug` overrides the forum's slug

## `s/retire-forum-topic`

Replace a migrated forum topic with a pointer to the checked destination in `spec/forum-migration.md`. The default is a dry run.

- `s/retire-forum-topic --section cv` - dry run for a section of the migration table
- `s/retire-forum-topic 69 --state retired` - check a legacy redirect without editing the forum
- `--apply` - back up the thread in `.private/forum-pointers/originals/`, replace Marcus's first post with a link, close the topic and mark it `pointer`. Other people's replies stay unchanged. Threads with follow-ups by Marcus need manual review first. The command uses `dsc` and its `bawmedical` configuration; set `DSC` to use a different binary. Legacy soft-deleted topics are read-only (R41).

## `s/new-talk`

Create a talk page, register its short URL, and run `s/sync-talks`. Fill in the description and summary. With `--slides`, replace the comment under `## Slide text` with reviewed extracts using the [procedure above](#ssync-talks).

- `s/new-talk 2027 my-talk --title "My talk" --when "12 March 2027" --date 2027-03-12 --event "Event" --slides https://... --short mytalk --tag open-source`

## `s/cv-pdf`

Rebuild `docs/cv/marcus-baw-cv.pdf` from the CV page with WeasyPrint. Run it after editing the CV; needs `./.venv/bin/pip install -r requirements-pdf.txt` once.

- `s/cv-pdf --check` - fail if the CV changed since the PDF was built (CI and the pre-commit hook)

## `s/linkcheck`

After `s/build`, check that every internal link, asset and `#anchor` in `site/` resolves. External links are not checked.

## `s/check-size`

Fail if a committed file is over 10 MB, or the built site is over 500 MB.

## `s/install-hooks`

Opt in to the pre-commit hook in `.githooks/`, which runs the nav, talk-list and CV checks and `reuse lint`.
