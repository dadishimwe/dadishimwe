# Hosting notes

## Stack

| Piece | Detail |
|-------|--------|
| Source | GitHub repo `dadishimwe/dadishimwe` |
| Build | `.github/workflows/pages-deploy.yml` (Jekyll + Chirpy on push to `main`) |
| Host | GitHub Pages |
| Config `url` | `https://blog.dadishimwe.com` in `_config.yml` |
| Repo `CNAME` | `dadishimwe.com` (root file — what Pages publishes as the custom domain) |

If the live hostname and `_config.yml` `url` disagree, canonical links and Open Graph URLs can be wrong. Prefer one hostname: update **both** `CNAME` and `url` together, then redeploy.

## DNS (Cloudflare or any DNS)

1. GitHub → repo → **Settings → Pages**: set the custom domain to match `CNAME`, enable **Enforce HTTPS** after DNS verifies.
2. DNS examples:
   - **Apex** (`dadishimwe.com`): use GitHub Pages A records (or Cloudflare CNAME flattening / ALIAS to `dadishimwe.github.io`).
   - **Subdomain** (`blog.dadishimwe.com`): `CNAME` → `dadishimwe.github.io`.
3. Cloudflare: start **DNS only** (grey cloud) until the Pages certificate is issued; orange-cloud proxy afterward needs SSL mode **Full (strict)**.

## After domain changes

1. Edit root `CNAME` and `_config.yml` `url` to the same host (with `https://` only in `url`).
2. Push to `main` (or **Actions → Build and Deploy → Run workflow**).
3. Confirm HTTPS and that sidebar / absolute links use the expected host.

## Local preview

```bash
bundle exec jekyll serve
# http://127.0.0.1:4000/
```

`JEKYLL_ENV=production` (set in the deploy workflow) enables production-only bits such as PWA registration.

## Link check / QA

See [`docs/qa.md`](qa.md). Weekly + on-demand CI: `.github/workflows/link-check.yml`.