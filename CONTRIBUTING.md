# Contributing (personal site conventions)

## Categories and tags

Categories are areas of work. Use exactly one parent and usually one child:

```yaml
categories: [Parent, Child]
```

| Parent | Allowed children |
|--------|------------------|
| Personal Projects | Robotics, Platforms, Aviation, Murugo |
| Current Career | Networking, Cybersecurity, Software, Data Science, AI |
| Open Source | Meshtastic, OpenWrt, LibreOffice, Yjs |
| Just for Fun | Formula 1, Manim, Netscope |
| Learning | MIT Emerging Talent, Datacents, Universal AI |
| Photography | Tech, Nature |

Do not reuse the same child name under two parents (Chirpy flattens category names).

Tags are technologies and concepts:

- Lowercase, hyphenated (`machine-learning`, not `machine learning`)
- Prefer 2–5 tags per post
- Only add a tag if you expect at least two posts, or it names a major technology
- Target roughly 30 tags site-wide

## Confidentiality

Before publishing case studies: no client names/logos without permission; no IPs, credentials, serials, internal hostnames, exact topologies, or pricing.

## Images

See `docs/image-guide.md`. Drop raw camera files in `assets/img/new/` (gitignored); convert to WebP before committing.

## Hosting and QA

- Domain / Pages / DNS: `docs/hosting.md`
- Smoke, Lighthouse, link check: `docs/qa.md`
