# QA checklist (Phase 6+)

## Smoke (after each deploy)

- [ ] Home hero + featured projects render; intro only once per session (Skip / Escape work)
- [ ] Dark / light toggle; mobile sidebar
- [ ] Projects filters; Gallery filters + lightbox (Escape, arrows)
- [ ] Archives year groups + thumbs; Categories expand; Tags search
- [ ] About resume + PDF link

## Accessibility

- [ ] Tab through home CTAs, nav, gallery chips, lightbox controls
- [ ] Visible focus rings on chips / buttons
- [ ] `prefers-reduced-motion`: no hello-intro overlay; gallery layout still works

## Performance

Prefer measuring **local** `_site` to avoid CDN/font noise, then spot-check live.

```bash
bundle exec jekyll build
npx --yes serve _site -p 4173
# Chrome DevTools → Lighthouse → Mobile on /, /projects/, /gallery/, one post
```

Targets: ≥90 performance / a11y / best practices / SEO on those URLs when feasible.

## Link check (local)

```bash
bundle exec jekyll build
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
# Internal links/images/scripts (html-proofer, already in the Gemfile toolchain):
bundle exec htmlproofer _site \
  --disable-external \
  --ignore-urls "/^http:\/\/127.0.0.1/,/^http:\/\/0.0.0.0/,/^http:\/\/localhost/,/^javascript:/"
```

CI uses lychee offline against `_site` (`.github/workflows/link-check.yml`). Run that workflow manually from the Actions tab anytime.