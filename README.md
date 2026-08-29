# marcusbaw.com

Marcus Baw's personal Hugo site, based on the design introduced by Anchit Chandran in 2023.

## Development

Install [Hugo Extended 0.165.0](https://github.com/gohugoio/hugo/releases/tag/v0.165.0), then run:

```sh
s/serve
```

Open <http://localhost:1313/>. Build the production site into the ignored `public/` directory with:

```sh
s/build
```

## Deployment

`.github/workflows/pages.yml` builds and deploys the site to GitHub Pages on pushes to `main` or `live`. GitHub repository settings must use **Settings -> Pages -> Source: GitHub Actions**.

The Pages custom domain is `marcusbaw.com`; GitHub manages the deployment certificate and redirects `www` to the apex. Preserve the `_atproto.marcusbaw.com` TXT record with value `did=did:plc:zmd7o24k5bdpnwwkk7qrufd7` because it verifies the [`@marcusbaw.com`](https://bsky.app/profile/marcusbaw.com) Bluesky handle.

## Baseline

The design and content structure were restored from commit `d6daa2d`, the final 2023 version before the temporary 2026 holding page. The copied Puppet/Hux theme, Bootstrap, jQuery, Font Awesome, search code, StaticCMS configuration, copy, and public profile links are retained as an explicit migration baseline and require review before being treated as current.
