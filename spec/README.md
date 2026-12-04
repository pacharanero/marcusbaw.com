# marcusbaw.com specification

This folder specifies the rebuild of marcusbaw.com as a Zensical personal site that becomes the canonical home for everything about Marcus Baw: presentations, CV, writing, media appearances and press, projects, publications, and making and music. It takes over the personal content now on the Baw Medical forum.

The first release replaces the 2023 Hugo site with a landing page, the CV, the two existing blog posts and the 2026 presentations. Everything else, including the forum content, is migrated in afterwards, one content type and one year at a time.

## Reading order

1. [site.md](site.md) - what the site is, how it is built, and the decisions already made.
2. [ubiquitous-language.md](ubiquitous-language.md) - the terms to use for talks, decks and URLs.
3. [content-inventory.md](content-inventory.md) - what exists today and where it lives.
4. [forum-migration.md](forum-migration.md) - every bawmedical.co.uk topic that moves here, its target section and its migration state.
   [other-writing.md](other-writing.md) - writing elsewhere (Medium, Hashnode, Open Health Hub) and what moves here.
5. [roadmap.md](roadmap.md) - the work queue, with stable `R` codes.
6. [queries.md](queries.md) - open questions that need Marcus's decision, with recommendations.

## Which file owns what

- Decisions live in `site.md`. When a query is answered, move the answer into `site.md` and mark the query resolved.
- Work items live only in `roadmap.md`. Refer to them by code (`complete R6`, `blocks R8`).
- Open questions live only in `queries.md`, with `Q` codes that are never reused.

## Engineering standards

This repository follows Marcus's house style at <https://github.com/pacharanero/house-style>, in particular `docs.md` (Zensical), `ui.md`, `writing.md`, `presentations.md`, `licensing.md` and `specs.md`. Where this spec and house style disagree, this spec records the deliberate exception and its reason.
