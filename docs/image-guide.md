# Image guide (performance)

## Where files go

| Use | Path | Notes |
|-----|------|--------|
| Post hero / in-article | `assets/img/` or `assets/img/posts/<series>/` | One folder per series (e.g. `posts/drone-1/`); WebP, max ~1600px |
| Raw camera dumps | `assets/img/new/` (temporary) | Convert out of here; do not link posts at these originals |
| Archive thumbnails | `assets/img/thumbs/` | ~128–160px wide, referenced via `image.thumb` in front matter |
| Link previews | `assets/img/og/` | 1200x630 JPEG, referenced via `image.path` in front matter |
| Project covers | `assets/img/projects/` | ~1200px wide max |
| Gallery | `assets/img/gallery/` + `thumbs/` | Full ~1600px + ~480px thumbs; register in `_data/gallery.yml` |
| Profile / brand | `assets/img/profile.jpeg` (or `.webp`) | Under ~150 KB |

## Extension / format

Prefer **WebP** for photos, screenshots, and covers:

- Smaller than JPEG/PNG at similar quality
- Supported in all modern browsers
- Use **JPEG** only if you need maximum compatibility without a `<picture>` fallback
- Use **PNG** only for sharp UI chrome / diagrams with few colours (or convert those to WebP too)
- Avoid shipping multi‑MB PNG/JPEG masters in the repo

## Size targets

| Role | Max long edge | Target file size |
|------|---------------|------------------|
| In-post image | 1200–1600px | under ~200–300 KB |
| Project cover | ~1200px | under ~200 KB |
| Archive / card thumb | 128–320px | under ~15 KB |
| Gallery full | 1200–1600px | under ~450 KB |
| Gallery thumb | ~480px | under ~40 KB |
| Profile | ~800px | under ~150 KB |

Always set `width` / `height` (or CSS aspect-ratio) and `loading="lazy"` except LCP/hero images.

## Front matter for archives

```yaml
image:
  path: /assets/img/og/openwrt-raspberry-pi.jpg     # 1200x630 link preview
  thumb: /assets/img/thumbs/openwrt-raspberry-pi.webp # archive thumbnail
  alt: OpenWRT on Raspberry Pi
```

Only add thumbs for posts with a real visual (hardware, diagrams, dashboards). Text-only posts stay clean.

## Convert locally

```bash
# thumb
sips -Z 160 input.jpg --out /tmp/t.png
cwebp -q 75 /tmp/t.png -o assets/img/thumbs/name.webp

# in-post
sips -Z 1200 input.jpg --out /tmp/lg.jpg
cwebp -q 78 /tmp/lg.jpg -o assets/img/posts/name.webp

# gallery (ImageMagick handles Pixel Motion Photos better than sips alone)
magick assets/img/new/PXL_….jpg -auto-orient -resize '1600x1600>' /tmp/g.jpg
cwebp -q 74 /tmp/g.jpg -o assets/img/gallery/name.webp
```

Drop raw dumps in `assets/img/new/` (gitignored). Curate into `_data/gallery.yml` with `width` / `height` / `tag` / captions — never commit the dump folder.
