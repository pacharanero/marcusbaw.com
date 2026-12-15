# Forum migration

marcusbaw.com becomes the canonical home for Marcus's personal content. Everything personal on bawmedical.co.uk moves here: the `cv`, `blog` and `marcus-baw` categories, 116 topics in all. The `services` category is Baw Medical business and stays on the forum. The rules for how a topic moves and what happens to it afterwards are in `site.md` under "Migration from bawmedical.co.uk".

Inventory taken from the public forum on 4 December 2026. No topic in these three categories has a reply from anyone other than Marcus; the only other posts are Marcus's own follow-ups and `system` auto-close notices. Re-check before retiring each batch (R34).

## Columns

- **Topic**: the forum topic ID. The topic is at `https://bawmedical.co.uk/t/<id>` and its raw Markdown at `https://bawmedical.co.uk/raw/<id>`.
- **Target**: the site section it moves to. `Check` means the right section needs Marcus's knowledge (Q14). `Merge` means a duplicate that folds into another topic (Q15). `Drop` means the topic is not migrated but its URL still redirects.
- **Redirect**: the marcusbaw.com address the topic's old forum URLs redirect to once it is retired; `s/retire-forum-topic` reads it. Dropped topics redirect to the nearest section.
- **Own posts**: how many posts Marcus wrote in the topic when more than one. Follow-ups are folded into the page, usually as a dated "Update" section.
- **State**: `listed`, then `migrated` once the page is live on marcusbaw.com. `pointer` means the original forum topic remains online with a link to the canonical page. `retired` is the legacy state for a soft-deleted topic with a permalink here (or an existing category pointer noted in the row).

## cv (3)

| Topic | Date | Title | Target | Redirect | Own posts | State |
| --- | --- | --- | --- | --- | --- | --- |
| 12 | 2019-10-23 | Dr Marcus Baw - CV 2026 | CV (`/cv/`). The cv category's definition topic, so it cannot be deleted: now titled "About the cv category" with a one-line pointer | `/cv/` | | retired |
| 69 | 2020-01-10 | Software Developer, Sysadmin and Health Technology CV | Drop; redirect to `/cv/` | `/cv/` | | retired |
| 703 | 2022-03-14 | Clinical Medicine CV | Drop; redirect to `/cv/` | `/cv/` | | retired |

## blog (40)

All move to the Blog with their original date. Posts with more than one of Marcus's posts get the follow-ups folded in.

| Topic | Date | Title | Target | Redirect | Own posts | State |
| --- | --- | --- | --- | --- | --- | --- |
| 1767 | 2026-10-13 | Using Bitwarden as your SSH Agent with an SSH config file | Blog: `/blog/2026/10/13/using-bitwarden-as-your-ssh-agent-with-an-ssh-config-file/` | `/blog/2026/10/13/using-bitwarden-as-your-ssh-agent-with-an-ssh-config-file/` | 2 | retired |
| 1640 | 2026-07-07 | SAFETY.md - Open Source Clinical Safety | Blog: `/blog/2026/07/07/safety-md-open-source-clinical-safety/` | `/blog/2026/07/07/safety-md-open-source-clinical-safety/` | | retired |
| 1261 | 2025-11-30 | Discourse as a Personal Journal | Blog: `/blog/2025/11/30/discourse-as-a-personal-journal/` | `/blog/2025/11/30/discourse-as-a-personal-journal/` | | retired |
| 1260 | 2025-11-29 | Discourse as a Personal Notebook | Blog: `/blog/2025/11/29/discourse-as-a-personal-notebook/` | `/blog/2025/11/29/discourse-as-a-personal-notebook/` | | retired |
| 1085 | 2025-03-18 | Being Outspoken Works! | Blog: `/blog/2025/03/18/being-outspoken-works/` | `/blog/2025/03/18/being-outspoken-works/` | | retired |
| 763 | 2023-03-09 | Publishing a Material for MkDocs site to Azure, with automatic branch/PR preview deployments | Blog: `/blog/2023/03/09/publishing-a-material-for-mkdocs-site-to-azure-with-automatic-branch-pr-preview-deployments/` | `/blog/2023/03/09/publishing-a-material-for-mkdocs-site-to-azure-with-automatic-branch-pr-preview-deployments/` | 2 | retired |
| 1073 | 2022-07-17 | How to get Office 365 (desktop version of Word) as a GP Locum in 2022 | Blog: `/blog/2022/07/17/how-to-get-office-365-desktop-version-of-word-as-a-gp-locum-in-2022/` | `/blog/2022/07/17/how-to-get-office-365-desktop-version-of-word-as-a-gp-locum-in-2022/` | | retired |
| 1074 | 2022-06-29 | "Population Health Management" and what it means for Privacy | Blog: `/blog/2022/06/29/population-health-management-and-what-it-means-for-privacy/` | `/blog/2022/06/29/population-health-management-and-what-it-means-for-privacy/` | | retired |
| 680 | 2021-11-13 | Why you don't need a separate 'document store' for your Discourse online community | Blog: `/blog/2021/11/13/why-you-don-t-need-a-separate-document-store-for-your-discourse-online-community/` | `/blog/2021/11/13/why-you-don-t-need-a-separate-document-store-for-your-discourse-online-community/` | | retired |
| 864 | 2021-05-18 | No, you do not need a Domain Specific Language (DSL) for Clinical Decision Support or Clinical Calculators. | Blog: `/blog/2021/05/18/no-you-do-not-need-a-domain-specific-language-dsl-for-clinical-decision-support-or-clinical-calculators/` | `/blog/2021/05/18/no-you-do-not-need-a-domain-specific-language-dsl-for-clinical-decision-support-or-clinical-calculators/` | | retired |
| 297 | 2021-03-07 | What I Use (2021) | Blog: `/blog/2021/03/07/what-i-use-2021/` | `/blog/2021/03/07/what-i-use-2021/` | | retired |
| 1075 | 2021-01-31 | Why we chose Python for the RCPCH Digital Growth Charts project | Blog: `/blog/2021/01/31/why-we-chose-python-for-the-rcpch-digital-growth-charts-project/` | `/blog/2021/01/31/why-we-chose-python-for-the-rcpch-digital-growth-charts-project/` | | retired |
| 203 | 2020-12-07 | Royal Colleges 3.0: 'Best Practice As Code' | Blog: `/blog/2020/12/07/royal-colleges-3-0-best-practice-as-code/` | `/blog/2020/12/07/royal-colleges-3-0-best-practice-as-code/` | 4 | retired |
| 1077 | 2020-07-08 | The NHS as an unassailable Public-Private Wealth Transfer Mechanism | Blog: `/blog/2020/07/08/the-nhs-as-an-unassailable-public-private-wealth-transfer-mechanism/` | `/blog/2020/07/08/the-nhs-as-an-unassailable-public-private-wealth-transfer-mechanism/` | | retired |
| 163 | 2020-06-09 | Set up Bluetooth toggling via keyboard shortcut | Blog: `/blog/2020/06/09/set-up-bluetooth-toggling-via-keyboard-shortcut/` | `/blog/2020/06/09/set-up-bluetooth-toggling-via-keyboard-shortcut/` | | retired |
| 116 | 2020-02-06 | Clinical Software Usability Questions | Blog: `/blog/2020/02/06/clinical-software-usability-questions/` | `/blog/2020/02/06/clinical-software-usability-questions/` | 2 | retired |
| 81 | 2018-11-14 | The TRUD Must Die | Blog: `/blog/2018/11/14/the-trud-must-die/` | `/blog/2018/11/14/the-trud-must-die/` | | retired |
| 80 | 2018-06-18 | Open Source Is The Only Way For Medicine | Blog: `/blog/2018/06/18/open-source-is-the-only-way-for-medicine/` | `/blog/2018/06/18/open-source-is-the-only-way-for-medicine/` | 3 | pointer |
| 82 | 2017-11-14 | There's no such thing as a free Launch (or maybe there is)... Launchers on Linux in 2017 | Blog: `/blog/2017/11/14/there-s-no-such-thing-as-a-free-launch-or-maybe-there-is-launchers-on-linux-in-2017/` | `/blog/2017/11/14/there-s-no-such-thing-as-a-free-launch-or-maybe-there-is-launchers-on-linux-in-2017/` | | retired |
| 85 | 2017-08-03 | Using Reveal.js for presentations, with a (mostly) offline git-based workflow, and free GitHub Pages hosting | Blog (links to 51; Q15): `/blog/2017/08/03/using-reveal-js-for-presentations-with-a-mostly-offline-git-based-workflow-and-free-github-pages-hosting/` | `/blog/2017/08/03/using-reveal-js-for-presentations-with-a-mostly-offline-git-based-workflow-and-free-github-pages-hosting/` | 2 | retired |
| 47 | 2017-01-27 | Govroam, the NHS, and WiFi | Blog: `/blog/2017/01/27/govroam-the-nhs-and-wifi/` | `/blog/2017/01/27/govroam-the-nhs-and-wifi/` | | retired |
| 83 | 2016-11-04 | Everything Is Awesome! in Health IT | Blog: `/blog/2016/11/04/everything-is-awesome-in-health-it/` | `/blog/2016/11/04/everything-is-awesome-in-health-it/` | | retired |
| 84 | 2016-10-13 | #dissentingdigital | Blog: `/blog/2016/10/13/dissentingdigital/` | `/blog/2016/10/13/dissentingdigital/` | 2 | retired |
| 49 | 2016-09-29 | NHS Staff WiFi - an overview | Blog: `/blog/2016/09/29/nhs-staff-wifi-an-overview/` | `/blog/2016/09/29/nhs-staff-wifi-an-overview/` | | retired |
| 48 | 2016-09-29 | Scraping Google Groups to Discourse | Blog: `/blog/2016/09/29/scraping-google-groups-to-discourse/` | `/blog/2016/09/29/scraping-google-groups-to-discourse/` | | retired |
| 50 | 2016-04-15 | Presentations via Chromecast | Blog: `/blog/2016/04/15/presentations-via-chromecast/` | `/blog/2016/04/15/presentations-via-chromecast/` | | retired |
| 51 | 2016-03-30 | Using Reveal.js for presentations, with a (mostly) offline git-based workflow, and free hosting | Blog (links to 85; Q15): `/blog/2016/03/30/using-reveal-js-for-presentations-with-a-mostly-offline-git-based-workflow-and-free-hosting/` | `/blog/2016/03/30/using-reveal-js-for-presentations-with-a-mostly-offline-git-based-workflow-and-free-hosting/` | | retired |
| 52 | 2015-07-20 | Discoursehacking - adding Badges to Users, in bulk, in Discourse | Blog: `/blog/2015/07/20/discoursehacking-adding-badges-to-users-in-bulk-in-discourse/` | `/blog/2015/07/20/discoursehacking-adding-badges-to-users-in-bulk-in-discourse/` | 2 | retired |
| 53 | 2015-03-11 | A Discourse Toolkit for the Rails Console #discoursehacking | Blog: `/blog/2015/03/11/a-discourse-toolkit-for-the-rails-console-discoursehacking/` | `/blog/2015/03/11/a-discourse-toolkit-for-the-rails-console-discoursehacking/` | | retired |
| 54 | 2015-03-10 | How to work around EMIS Web's locked Task modal window | Blog: `/blog/2015/03/10/how-to-work-around-emis-web-s-locked-task-modal-window/` | `/blog/2015/03/10/how-to-work-around-emis-web-s-locked-task-modal-window/` | | retired |
| 55 | 2014-09-29 | September 2014 - 2nd National NHS WiFi Survey | Blog: `/blog/2014/09/29/september-2014-2nd-national-nhs-wifi-survey/` | `/blog/2014/09/29/september-2014-2nd-national-nhs-wifi-survey/` | 2 | retired |
| 56 | 2014-09-08 | Get the Apple MagicMouse 'back' feature with a Logitech M305 mouse and Ubuntu or Linux Mint | Blog: `/blog/2014/09/08/get-the-apple-magicmouse-back-feature-with-a-logitech-m305-mouse-and-ubuntu-or-linux-mint/` | `/blog/2014/09/08/get-the-apple-magicmouse-back-feature-with-a-logitech-m305-mouse-and-ubuntu-or-linux-mint/` | 2 | retired |
| 57 | 2014-05-09 | Child health centiles... doing them in code part 1 | Blog: `/blog/2014/05/09/child-health-centiles-doing-them-in-code-part-1/` | `/blog/2014/05/09/child-health-centiles-doing-them-in-code-part-1/` | | retired |
| 58 | 2014-03-06 | When is Open Source not Open Source? | Blog: `/blog/2014/03/06/when-is-open-source-not-open-source/` | `/blog/2014/03/06/when-is-open-source-not-open-source/` | | retired |
| 59 | 2013-12-08 | Here's a handy cut'n'paste-able block to add when that NHS policy document needs to be just one meaningless paragraph longer... | Blog: `/blog/2013/12/08/here-s-a-handy-cut-n-paste-able-block-to-add-when-that-nhs-policy-document-needs-to-be-just-one-meaningless-paragraph-longer/` | `/blog/2013/12/08/here-s-a-handy-cut-n-paste-able-block-to-add-when-that-nhs-policy-document-needs-to-be-just-one-meaningless-paragraph-longer/` | | retired |
| 60 | 2013-12-02 | StrangeWiki - a clinical wiki | Blog: `/blog/2013/12/02/strangewiki-a-clinical-wiki/` | `/blog/2013/12/02/strangewiki-a-clinical-wiki/` | | retired |
| 61 | 2013-09-29 | May 2013 - National NHS WiFi survey | Blog: `/blog/2013/09/29/may-2013-national-nhs-wifi-survey/` | `/blog/2013/09/29/may-2013-national-nhs-wifi-survey/` | | retired |
| 64 | 2013-05-28 | Please Sir, can we have a Library? | Blog: `/blog/2013/05/28/please-sir-can-we-have-a-library/` | `/blog/2013/05/28/please-sir-can-we-have-a-library/` | | retired |
| 66 | 2012-11-19 | An Internet Museum of General Practice Computing? | Blog: `/blog/2012/11/19/an-internet-museum-of-general-practice-computing/` | `/blog/2012/11/19/an-internet-museum-of-general-practice-computing/` | | retired |
| 67 | 2011-08-01 | Local Referral Maps - Wigan & Leigh | Blog: `/blog/2011/08/01/local-referral-maps-wigan-leigh/` | `/blog/2011/08/01/local-referral-maps-wigan-leigh/` | | retired |

## marcus-baw (73)

A mixed archive. Proposed targets are from titles only; `Check` rows and every proposal are confirmed when the topic is read during import. Press items are other people's articles: the site gives the headline, publication, date, a short quotation where useful, and a link, not the full text (see `site.md`, Rights and privacy).

| Topic | Date | Title | Target | Redirect | Own posts | State |
| --- | --- | --- | --- | --- | --- | --- |
| 794 | 2023-09-27 | About the marcus-baw category | Drop. The marcus-baw category's definition topic: kept, with a one-line pointer | `/` | | retired |
| 1688 | 2026-08-13 | Bristol NHS FT launches website built on new open source platform | Media: press (`/media/`) | `/media/` | | retired |
| 1439 | 2026-02-24 | The case for NHS-owned, open software - Digital Health podcast | Media: appearance | `/media/` | 2 | retired |
| 1248 | 2025-11-18 | Archives of Disease in Childhood - RCPCH incubator: a new model for building open, sustainable digital health | Publications | `/publications/#journal-articles` | 2 | retired |
| 1210 | 2025-08-27 | Reasons Not To Use WhatsApp for Professional Purposes | Blog: `/blog/2025/08/27/reasons-not-to-use-whatsapp-for-professional-purposes/` | `/blog/2025/08/27/reasons-not-to-use-whatsapp-for-professional-purposes/` | | retired |
| 1094 | 2025-04-08 | Guitarist on several songs on Harrison Rimmer album "Cheaper Than Therapy" | Music (`/music/`) | `/music/` | | retired |
| 1044 | 2024-12-19 | Let's Do Digital 'In-House Development' Debate 2022 | Presentations 2022 | `/presentations/2022/lets-talk-digital-debate/` | | retired |
| 1043 | 2024-12-18 | Let's Do Digital Christmas Webinar 2024 | Presentations 2024 | `/presentations/2024/ositowfm-lets-do-digital/` | | retired |
| 953 | 2024-06-15 | 2012 OpenGPSoC Presentation | Presentations 2012 | `/presentations/2012/opengpsoc/` | | retired |
| 917 | 2024-02-23 | Forth Valley goes live with RCPCH GrowthAPI, Morse EPR integration | Media: press (`/media/`) | `/media/` | | retired |
| 906 | 2024-01-31 | Quoted in article on GP remote working (iQ magazine) | Media: press (`/media/`) | `/media/` | | retired |
| 904 | 2024-01-29 | Instructable: Hack a Swiss Army Knife to Have a Carbon Steel Blade | Making (`/making/`) | `/making/` | | retired |
| 892 | 2024-01-18 | Concerns over new laws that could end use of WhatsApp in the NHS | Media: press (`/media/`) | `/media/` | 2 | retired |
| 880 | 2023-12-12 | Debunk of Observer Article on Federated Data Platform | Blog: `/blog/2023/12/12/debunk-of-observer-article-on-federated-data-platform/` | `/blog/2023/12/12/debunk-of-observer-article-on-federated-data-platform/` | | retired |
| 875 | 2023-11-15 | On what planet is this sale of identifiable patient data acceptable? | Blog, if the text of the linked X post is found (Q14); otherwise Drop | `/blog/` | | listed |
| 871 | 2023-11-08 | RCPCH Digital Growth Charts presentation at BCS PHCSG Conference 2023 | Presentations 2023; absorbs 820 | `/presentations/2023/rcpch-dgc-bcs-phcsg-conference/` | | retired |
| 872 | 2023-11-08 | "Digital Child Growth Assessment - from print to digital for better child health" - HTN NOW November 2020 | Presentations 2020 | `/presentations/2020/htn-now-digital-child-growth/` | | retired |
| 860 | 2023-10-23 | Set up the 2020 Official RCGP COVID Response Forum | Projects | `/projects/#rcgp-covid-19-forum` | | retired |
| 859 | 2023-10-23 | Founded Leigh Hackspace | Projects | `/projects/#leigh-hackspace` | | retired |
| 824 | 2023-10-21 | Volunteer-led NHoS project ending after legal challenge | Media: press (`/media/`) | `/media/` | | retired |
| 823 | 2023-10-21 | Campaigners warn NHS still not transparent about FDP bidder | Media: press (`/media/`) | `/media/` | | retired |
| 822 | 2023-10-21 | Rewired Big Debate: How can the NHS Gain Maximum Benefit from Tech and Data? | Media: appearances, as the Rewired Big Debate entry (`/media/`) | `/media/` | | retired |
| 821 | 2023-10-21 | Exclusive: NHS hospitals told to share patient data with US 'spy-tech' firm | Drop: an openDemocracy article that does not mention Marcus | `/media/` | | retired |
| 820 | 2023-10-21 | BCS Primary Health Care Specialist Group Conference 2023 | Merge into 871 (Presentations 2023) | `/presentations/2023/rcpch-dgc-bcs-phcsg-conference/` | | retired |
| 795 | 2023-09-25 | A Modern Guide To Networks (book) | Publications (book chapter with Louise Wilson) | `/publications/#book-chapters` | | retired |
| 826 | 2023-09-18 | Digital Health Networks webinar debates Federated Data Platform | Media: appearances (`/media/`) | `/media/` | | retired |
| 827 | 2023-07-13 | Digital Health Networks Debate: "The NHS is ready for clinical use of AI - Ep 2" | Media: appearances (`/media/`) | `/media/` | | retired |
| 840 | 2023-05-17 | Yorkshire Bylines: "A very dangerous precedent": doctors share concerns over Palantir bid for NHS England data contract | Media: press (`/media/`) | `/media/` | | retired |
| 772 | 2023-04-18 | "Wood Wash" - DIY wax and oil based wood preservative which is better than anything you can buy | Making: `/making/wood-wash/` | `/making/wood-wash/` | | retired |
| 825 | 2023-03-20 | Speakers raise doubts about FDP Palantir bid in Rewired Big Debate | Media: press (`/media/`) | `/media/` | | retired |
| 849 | 2023-03-17 | Why Palantir's latest NHS land-grab is such bad news | Media: press (`/media/`) | `/media/` | | retired |
| 837 | 2023-01-01 | OpenUK's 2023 New Year's Honours List - OpenUK | Media: press (`/media/`) and a CV line | `/media/` | | retired |
| 828 | 2022-12-28 | Let's stop pointless reorganisations in NHS IT | Publications: articles (`/publications/`) | `/publications/` | | retired |
| 836 | 2022-12-02 | Our Right To Know: What's the government doing with NHS health data? | Media: appearances (`/media/`) | `/media/` | | retired |
| 839 | 2022-11-25 | NHS breaks up £400mn data contract in response to privacy concerns | Media: press (`/media/`) | `/media/` | 2 | retired |
| 844 | 2022-11-23 | The 2022 Digital Academy Summit - Operational Uses of Data for Improvements to Clinical Pathways | Presentations 2022: `2022/digital-academy-summit-panel` (panel, no slides) | `/presentations/2022/digital-academy-summit-panel/` | | retired |
| 850 | 2022-04-21 | Guitarist on 'The South' on Harrison Rimmer's debut album 'Larkholme' | Music (`/music/`) | `/music/` | | retired |
| 861 | 2022-03-27 | About the RCPCH Epilepsy12 Audit Engine | Projects (and Presentations 2022) | `/projects/#rcpch-audit-engine-and-epilepsy12-platform` | | retired |
| 700 | 2022-03-03 | I'm an Electronic Frontier Foundation Member! | Drop | `/` | | retired |
| 833 | 2022-02-01 | NHS-R Podcast Episode 6 - Marcus Baw | Media: appearances (`/media/`) | `/media/` | | retired |
| 851 | 2021-09-28 | Open Data Saves Lives: Unconference | Merged into the talk page `2021/ositowfm-odsl` (the same event) | `/presentations/2021/ositowfm-odsl/` | | retired |
| 540 | 2021-07-21 | GPDPR (GP Data Sharing) - Outcomes from Session 28 of ODSL | Media: appearances, merged with 843 (the same 8 July 2021 event) | `/media/` | | retired |
| 843 | 2021-07-07 | #OpenDataSavesLives - GP Data Special | Media: appearances (`/media/`) | `/media/` | | retired |
| 831 | 2021-06-20 | #060 Open Source is the Future of Medicine - Dr Marcus Baw (Big Picture Medicine podcast) | Media: appearances (`/media/`) | `/media/` | | retired |
| 858 | 2021-06-15 | GP Data for Planning and Research (GPDPR) and your practice | Media: appearances (`/media/`) | `/media/` | | retired |
| 428 | 2021-06-07 | Interview for HTN on Clinicians Who Code | Media: press, merged into 832 (Q15) | `/media/` | | retired |
| 832 | 2021-06-06 | Interview Series: clinicians that code, Dr Marcus Baw and Dr Simon Chapman - htn | Media: press (`/media/`) | `/media/` | | retired |
| 196 | 2020-11-10 | Royal Colleges 3.0 | Presentations 2020: merged into `2020/htn-now-digital-child-growth`; slides not yet found | `/presentations/2020/htn-now-digital-child-growth/` | 3 | retired |
| 830 | 2020-10-11 | SARDisms 06 - Marcus Baw | Media: appearances (`/media/`) | `/media/` | 3 | retired |
| 857 | 2020-09-19 | FCI Webinar - "How to fix a national clinical safety issue...." - starting the conversation | Presentations 2020 (chaired, with slides) | `/presentations/2020/fci-fixing-a-national-clinical-safety-issue/` | | retired |
| 848 | 2020-09-17 | International Federation for Integrated Care (ICIC) Virtual Conference 2020 | Presentations 2020 | `/presentations/2020/icic-integrated-care-apis/` | | retired |
| 852 | 2020-08-26 | Microsoft mono-culture 'putting NHS at risk of cyber attack' | Media: press (`/media/`) | `/media/` | | retired |
| 829 | 2020-07-08 | The NHS as a Public-Private Wealth Transfer Mechanism | Merged into 1077: `/blog/2020/07/08/the-nhs-as-an-unassailable-public-private-wealth-transfer-mechanism/` (Q15) | `/blog/2020/07/08/the-nhs-as-an-unassailable-public-private-wealth-transfer-mechanism/` | | retired |
| 853 | 2019-07-09 | Amazon in NHS deal to give patients medical tips | Media: press (`/media/`) | `/media/` | | retired |
| 856 | 2019-07-03 | GNCR Webinar: Getting the most out of Discourse (short version) | Media: appearances (`/media/`) | `/media/` | | retired |
| 902 | 2019-01-04 | Instructable: Hack a LOMO Drybag With Side-strap Patches | Making (`/making/`) | `/making/` | 2 | retired |
| 846 | 2018-08-23 | Cawoodstock - a free grassroots music festival in Cawood, Yorkshire | Music (`/music/`) | `/music/` | | retired |
| 847 | 2018-07-16 | Digital Health Summer Schools - Hack Days 2019 | Projects (Digital Health Summer Schools Hack Days) | `/projects/#digital-health-summer-schools-hack-days` | | retired |
| 854 | 2018-01-18 | NHS: Thanks for the free work, Linux nerds, now face our trademark cops | Media: press (`/media/`) | `/media/` | | retired |
| 1150 | 2017-11-14 | 2017 NHoS Presentation RedHat Leeds | Presentations 2017 | `/presentations/2017/nhos-redhat-leeds/` | | retired |
| 868 | 2017-10-11 | Essential Apps for the busy GP - presentation at BCS PHCSG Education Day | Presentations 2017 | `/presentations/2017/phcsg-education-day-apps-for-gps/` | | retired |
| 835 | 2017-04-17 | An appointment with Dr Hacker \| BCS | Media: press (`/media/`) | `/media/` | | retired |
| 845 | 2016-11-01 | Clinical Usability Survey - Dr Marcus Baw & Jon Hoeksma | Merged into the talk page `2016/ehilive-clinical-usability` | `/presentations/2016/ehilive-clinical-usability/` | 2 | retired |
| 855 | 2016-08-16 | Leigh Hackspace fuels a small town's creativity and digital ambitions | Media: press (`/media/`) | `/media/` | | retired |
| 841 | 2015-09-23 | NHS Hack Day Manchester 2015 | Projects (NHS Hack Day Manchester) | `/projects/#nhs-hack-day-manchester` | | retired |
| 838 | 2014-10-20 | SCIMP 2014 Update on Informatics in the nMRCGP Curriculum | Presentations 2014 | `/presentations/2014/scimp-curriculum/` | | retired |
| 903 | 2014-06-28 | Instructable: Hack a Weber Rapidfire into an Awesome Woodstove | Making (`/making/`) | `/making/` | 2 | retired |
| 901 | 2014-06-07 | Instructable: Simple Self-filter Mash Tun for All-grain Beer | Making (`/making/`) | `/making/` | | retired |
| 62 | 2013-08-01 | Jan-Aug 2013 - SNOMED-CT Expert Group of the Joint GP IT Committee (JGPITC) | Projects (SNOMED CT in general practice) | `/projects/#snomed-ct-in-general-practice` | | retired |
| 63 | 2013-07-01 | July-Aug 2013 CTV3 to SNOMED-CT mapping tables clinical assurance | Projects (SNOMED CT in general practice) | `/projects/#snomed-ct-in-general-practice` | | retired |
| 842 | 2013-04-28 | NHS Hack Day presses for free wi-fi \| Digital Health | Media: press (`/media/`) | `/media/` | | retired |
| 65 | 2012-12-02 | RCGP Patient Online | Publications (RCGP Patient Online roadmap) | `/publications/#reports` | | retired |
| 834 | 2004-06-30 | Letter to the editor re JICS cover price | Publications | `/publications/#letters` | | retired |

## Category pages

When a category is empty it is not deleted. Its description, the first post of its definition topic, is replaced with one line pointing to the new section. Done for all three on 8 December 2026; the original text is in `.private/archives/forum-category-topics/`. A permalink cannot redirect a category that still exists, so the category URLs show the pointer rather than redirecting. Older permalinks to these categories from previous category names now redirect straight to marcusbaw.com: `cv` and `c/clinical-informatics` to `/cv/`. `c/marcusbaw-com/27` still resolves to the marcus-baw category by its ID, so it shows the pointer.

| Category | URL | Redirects to |
| --- | --- | --- |
| cv | `/c/cv/6` | `https://marcusbaw.com/cv/` |
| blog | `/c/blog/9` | `https://marcusbaw.com/blog/` |
| marcus-baw | `/c/marcus-baw/27` | `https://marcusbaw.com/` |
