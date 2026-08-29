# marcusbaw.com

A lightweight personal index for [Marcus Baw](https://marcusbaw.com/), built with Hugo and deployed to GitHub Pages.

## Development

Install [Hugo Extended 0.165.0](https://github.com/gohugoio/hugo/releases/tag/v0.165.0), then run:

```sh
s/serve
```

Open <http://localhost:1313/>. The site works without client-side JavaScript and has no external runtime dependencies.

Build the production site into the ignored `public/` directory with:

```sh
s/build
```

## Content

The homepage content and outbound links are in `content/_index.md`. The page structure is in `layouts/index.html`, with the visual system in `assets/css/site.css`.

The site is deliberately a selective index rather than a second blog or a copy of Baw Medical. Long-form writing, video, project documentation and consultancy information remain at their canonical destinations.

## Deployment

`.github/workflows/pages.yml` builds with pinned Hugo Extended 0.165.0 and deploys the generated `public/` directory on pushes to `main` or `live`. GitHub repository settings must use **Settings -> Pages -> Source: GitHub Actions**.

To roll back, revert the relevant site commit on the deployed branch. The resulting push rebuilds and redeploys the earlier source.

The Pages custom domain is `marcusbaw.com`; GitHub manages the deployment certificate and redirects `www` to the apex. At Cloudflare DNS, the apex uses GitHub Pages' documented A and AAAA records and `www` is a CNAME to `pacharanero.github.io`.

Preserve the `_atproto.marcusbaw.com` TXT record with value `did=did:plc:zmd7o24k5bdpnwwkk7qrufd7`; it verifies the [`@marcusbaw.com`](https://bsky.app/profile/marcusbaw.com) Bluesky handle.
