# Roadmap

Legend: [~] in progress, [ ] not started. Remove closed items and keep their history in Git. Never renumber or reuse codes. R1 to R47 and HS-1 to HS-9 have been assigned.

## Archive

- [~] **R18 - Earlier presentations.** Fill in missing events and dates (Q20). Check the [early deck review](content-inventory.md#export-review-r40-20-december-2026) before clearing any slides for the presentations repository (Q26).
- [~] **R23 - Recordings.** The cSUS results webinar and NHS Hack Day briefing need clearance before upload to Marcus's YouTube channel. See `.private/recordings/youtube-uploads.md`.
- [~] **R24 - Older writing.** Publish the approved Hackshop and NHS messaging posts (OHH-4 and OHH-5) on the next authorised deployment. Choose further posts from [Open Health Hub candidates](other-writing.md#open-health-hub-candidates) with Marcus (Q23). Keep original dates and discussion links.
- [~] **R41 - Forum pointers.** Leave soft-deleted topics and permalinks alone until a tested approach keeps old replies and revisions private. Topic 80 is the example of a public pointer. Changes to bawmedical.co.uk need Marcus's approval.

## Site and GitHub profile

- [~] **R47 - Search performance.** Verify Google Search Console and Bing Webmaster Tools access, submit the canonical sitemap and check processing. Record a private baseline with [s/search-performance](../s/README.md#ssearch-performance) and compare the next 28 days. Provider access is pending.

- [~] **R37 - GitHub profile.** Change the website field to `https://marcusbaw.com` in GitHub settings or with the `user` scope on the `gh` login.
- [ ] **HS-6 - Directory name.** Rename the local checkout from `marcusbaw.com-website` to `marcusbaw.com` to match the repository.
- [~] **HS-7 - Social preview.** Marcus to upload `design/social-preview.png` (1200 × 630) under the GitHub repository's Settings, Social preview. Check the shared link shows the branded card.
- [~] **HS-8 - Brand mark.** Compare the remaining candidates in the `designer` repository's `projects/marcusbaw-mark/` at favicon size and in monochrome. Exclude the ECG design. Once Marcus chooses, retain the SVG master, replace `docs/assets/mb-mark.svg` and record the reason in `site.md`.

## Later

- [ ] **R38 - Merge the recipes (optional).** Move `pacharanero/recipes` to `/recipes/` (Q17). Check theme overrides, navigation and assets. Redirect the old GitHub Pages URLs before switching off Pages there.
- [ ] **R42 - Email subscriptions.** Keep the [public RSS feed](https://marcusbaw.com/feed_rss_created.xml). Revisit email within £10/month including hosting, Mailgun overages and tax. The appraisal is in `.private/reports/Blog email subscriptions.md`.

<details>
<summary>R42 options and launch checks</summary>

- **Automatic sends:** check maintenance, first-run behaviour and permanent bounces for phpList with the [RSS Feed](https://github.com/bramley/phplist-plugin-rssfeed) and [Mailgun](https://github.com/bramley/phplist-plugin-mailgun) plugins. Compare Brevo Free and Buttondown Basic on daily limits and UK prices.
- **Manual sends:** listmonk handles signup and unsubscribe but needs an RSS integration. Allow 3-5 engineer-days for a GitHub Actions and Mailgun alternative with a separate consent backend. Check Mailgun allowances and unsubscribe scope.
- **Paid subscriptions:** consider [Ghost](https://ghost.org/pricing/) and Stripe fees. Check [self-hosted Ghost's Mailgun requirements](https://docs.ghost.org/newsletters), hosting costs, existing URLs and Git publishing.
- **Launch:** confirm opt-in, keep consent and suppression records private, test unsubscribe and bounce handling, and leave tracking off. Automate only from a separate feed of approved new posts. Backdated imports, edits and deployment retries must never send mail.

</details>

<details>
<summary>House style audit exceptions (4 December 2026)</summary>

This personal site uses `live`, `pages.yml` and CC-BY-SA-4.0 for code, templates and styles. It does not solicit contributions, so it omits contribution guidelines, a code of conduct and issue templates. The source link belongs in the footer. Link and size checks are covered by R26. Deck standards apply in the deck repositories.

</details>
