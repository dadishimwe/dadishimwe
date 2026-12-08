---
layout: page
title: Gallery
icon: fas fa-images
order: 3
---

<p class="gallery-intro">
  Field notes in stills — landscapes and garden details alongside build and networking gear.
  Filter by subject, then open any image for a larger view.
</p>

<div class="gallery" id="gallery" data-row-height="210">
  <div class="gallery__filters" id="gallery-filters" role="group" aria-label="Filter gallery">
    <button type="button" class="gallery__chip is-active" data-filter="all" aria-pressed="true">All</button>
    <button type="button" class="gallery__chip" data-filter="nature" aria-pressed="false">Nature</button>
    <button type="button" class="gallery__chip" data-filter="tech" aria-pressed="false">Tech</button>
  </div>

  <p class="gallery__status" id="gallery-status" aria-live="polite"></p>

  <div class="gallery__grid" id="gallery-grid">
    {% for image in site.data.gallery.images %}
    <button
      type="button"
      class="gallery__item"
      data-tag="{{ image.tag }}"
      data-src="{{ image.src | relative_url }}"
      data-width="{{ image.width }}"
      data-height="{{ image.height }}"
      data-caption="{{ image.caption | escape }}"
      data-alt="{{ image.alt | escape }}"
      aria-label="Open image: {{ image.alt | escape }}"
      style="aspect-ratio: {{ image.width }} / {{ image.height }};"
    >
      <img
        src="{{ image.thumb | relative_url }}"
        width="{{ image.width }}"
        height="{{ image.height }}"
        alt="{{ image.alt | escape }}"
        loading="lazy"
        decoding="async"
      >
    </button>
    {% endfor %}
  </div>
</div>

<div
  class="gallery-lightbox"
  id="gallery-lightbox"
  role="dialog"
  aria-modal="true"
  aria-hidden="true"
  hidden
>
  <div class="gallery-lightbox__backdrop" data-lightbox-close tabindex="-1"></div>
  <div class="gallery-lightbox__panel" role="document">
    <button type="button" class="gallery-lightbox__close" data-lightbox-close aria-label="Close">
      <i class="fas fa-times" aria-hidden="true"></i>
    </button>
    <button type="button" class="gallery-lightbox__nav gallery-lightbox__nav--prev" data-lightbox-prev aria-label="Previous image">
      <i class="fas fa-chevron-left" aria-hidden="true"></i>
    </button>
    <figure class="gallery-lightbox__figure">
      <img class="gallery-lightbox__img" id="gallery-lightbox-img" alt="" width="1600" height="900">
      <figcaption class="gallery-lightbox__caption" id="gallery-lightbox-caption"></figcaption>
    </figure>
    <button type="button" class="gallery-lightbox__nav gallery-lightbox__nav--next" data-lightbox-next aria-label="Next image">
      <i class="fas fa-chevron-right" aria-hidden="true"></i>
    </button>
  </div>
</div>

<script src="{{ '/assets/js/gallery.js' | relative_url }}" defer></script>
