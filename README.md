# marcusbaw.com

A lightweight personal portfolio and index for [Marcus Baw](https://marcusbaw.com/).

## Status

The active site is the dependency-free static content in `site/`, deployed to GitHub Pages by `.github/workflows/pages.yml` on pushes to `live`.

The Hugo, Netlify, and StaticCMS files at the repository root are retained temporarily as historical reference. They are not read or deployed by the Pages workflow.

## Development

```sh
python3 -m http.server --directory site 8000
```

Open <http://localhost:8000/>.

## Deployment

GitHub repository settings must use **Settings -> Pages -> Source: GitHub Actions**. Set the Pages custom domain to `marcusbaw.com` before changing DNS.

At Cloudflare DNS:

1. Delete the old apex `A` record, `@ -> 65.21.177.112`.
2. Add these apex records with Proxy status set to **DNS only** while GitHub verifies the domain and provisions its certificate:

| Type | Name | Content |
| --- | --- | --- |
| `A` | `@` | `185.199.108.153` |
| `A` | `@` | `185.199.109.153` |
| `A` | `@` | `185.199.110.153` |
| `A` | `@` | `185.199.111.153` |
| `AAAA` | `@` | `2606:50c0:8000::153` |
| `AAAA` | `@` | `2606:50c0:8001::153` |
| `AAAA` | `@` | `2606:50c0:8002::153` |
| `AAAA` | `@` | `2606:50c0:8003::153` |
| `CNAME` | `www` | `pacharanero.github.io` |

Preserve the existing `_atproto.marcusbaw.com` TXT record with value `did=did:plc:zmd7o24k5bdpnwwkk7qrufd7`; it verifies the [`@marcusbaw.com`](https://bsky.app/profile/marcusbaw.com) Bluesky handle.

Because this repository deploys through a custom GitHub Actions workflow, GitHub's current documentation says a `CNAME` file in the artifact is ignored and is not required. The custom domain must be saved in **Settings -> Pages** instead. Enable **Enforce HTTPS** after GitHub reports that the certificate is ready.
