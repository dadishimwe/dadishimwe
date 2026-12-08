(() => {
  const root = document.getElementById("gallery");
  const grid = document.getElementById("gallery-grid");
  const status = document.getElementById("gallery-status");
  const chips = document.querySelectorAll("#gallery-filters [data-filter]");
  const lightbox = document.getElementById("gallery-lightbox");
  const lbImg = document.getElementById("gallery-lightbox-img");
  const lbCaption = document.getElementById("gallery-lightbox-caption");
  if (!root || !grid || !lightbox || !lbImg) return;

  const items = Array.from(grid.querySelectorAll(".gallery__item"));
  const rowHeight = Number(root.getAttribute("data-row-height") || 210);
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let filter = "all";
  let visible = items.slice();
  let activeIndex = -1;
  let lastFocus = null;
  let resizeTimer = null;

  const visibleItems = () =>
    items.filter((item) => !item.hidden && item.getAttribute("data-tag"));

  function setStatus() {
    if (!status) return;
    const n = visible.length;
    const label = filter === "all" ? "photos" : `${filter} photos`;
    status.textContent = n === 0 ? "No photos in this filter." : `${n} ${label}`;
  }

  function applyFilter(next) {
    filter = next;
    chips.forEach((chip) => {
      const on = chip.getAttribute("data-filter") === filter;
      chip.classList.toggle("is-active", on);
      chip.setAttribute("aria-pressed", on ? "true" : "false");
    });
    items.forEach((item) => {
      const tag = item.getAttribute("data-tag") || "";
      item.hidden = !(filter === "all" || tag === filter);
    });
    visible = visibleItems();
    setStatus();
    layout();
  }

  function layout() {
    const width = grid.clientWidth;
    if (!width || !visible.length) {
      grid.style.height = "0px";
      return;
    }

    const gap = 8;
    let row = [];
    let rowAspect = 0;
    let y = 0;

    const flush = (isLast) => {
      if (!row.length) return;
      const totalGaps = gap * (row.length - 1);
      let h = rowHeight;
      if (!isLast || rowAspect * rowHeight + totalGaps >= width * 0.72) {
        h = (width - totalGaps) / rowAspect;
      }
      // Cap very tall rows from ultra-wide panoramas alone
      h = Math.min(Math.max(h, 120), 320);
      let x = 0;
      row.forEach((item, i) => {
        const aspect = Number(item.dataset.aspect);
        let w = aspect * h;
        if (i === row.length - 1 && (!isLast || row.length > 1)) {
          w = width - x;
        }
        item.style.position = "absolute";
        item.style.left = `${Math.round(x)}px`;
        item.style.top = `${Math.round(y)}px`;
        item.style.width = `${Math.round(w)}px`;
        item.style.height = `${Math.round(h)}px`;
        x += w + gap;
      });
      y += h + gap;
      row = [];
      rowAspect = 0;
    };

    visible.forEach((item) => {
      const w = Number(item.getAttribute("data-width")) || 1;
      const h = Number(item.getAttribute("data-height")) || 1;
      const aspect = w / h;
      item.dataset.aspect = String(aspect);
      const projected = (rowAspect + aspect) * rowHeight + gap * row.length;
      if (row.length && projected > width) flush(false);
      row.push(item);
      rowAspect += aspect;
    });
    flush(true);

    grid.classList.add("is-justified");
    grid.style.height = `${Math.max(0, y - gap)}px`;
  }

  function openLightbox(index) {
    visible = visibleItems();
    if (!visible.length) return;
    activeIndex = ((index % visible.length) + visible.length) % visible.length;
    const item = visible[activeIndex];
    lastFocus = document.activeElement;
    const src = item.getAttribute("data-src");
    const alt = item.getAttribute("data-alt") || "";
    const caption = item.getAttribute("data-caption") || "";
    const w = item.getAttribute("data-width") || "";
    const h = item.getAttribute("data-height") || "";

    lbImg.removeAttribute("src");
    lbImg.alt = alt;
    if (w) lbImg.width = Number(w);
    if (h) lbImg.height = Number(h);
    lbImg.src = src;
    lbCaption.textContent = caption;

    lightbox.hidden = false;
    lightbox.setAttribute("aria-hidden", "false");
    document.documentElement.classList.add("gallery-lightbox-open");
    const closeBtn = lightbox.querySelector("[data-lightbox-close].gallery-lightbox__close");
    (closeBtn || lightbox).focus({ preventScroll: true });
  }

  function closeLightbox() {
    if (lightbox.hidden) return;
    lightbox.hidden = true;
    lightbox.setAttribute("aria-hidden", "true");
    document.documentElement.classList.remove("gallery-lightbox-open");
    lbImg.removeAttribute("src");
    if (lastFocus && typeof lastFocus.focus === "function") {
      lastFocus.focus({ preventScroll: true });
    }
    activeIndex = -1;
  }

  function step(delta) {
    if (activeIndex < 0) return;
    openLightbox(activeIndex + delta);
  }

  chips.forEach((chip) => {
    chip.addEventListener("click", () => applyFilter(chip.getAttribute("data-filter")));
  });

  items.forEach((item, i) => {
    item.addEventListener("click", () => {
      visible = visibleItems();
      const idx = visible.indexOf(item);
      openLightbox(idx < 0 ? i : idx);
    });
  });

  lightbox.addEventListener("click", (event) => {
    if (event.target.closest("[data-lightbox-close]")) closeLightbox();
    if (event.target.closest("[data-lightbox-prev]")) step(-1);
    if (event.target.closest("[data-lightbox-next]")) step(1);
  });

  document.addEventListener("keydown", (event) => {
    if (lightbox.hidden) return;
    if (event.key === "Escape") {
      event.preventDefault();
      closeLightbox();
    } else if (event.key === "ArrowLeft") {
      event.preventDefault();
      step(-1);
    } else if (event.key === "ArrowRight") {
      event.preventDefault();
      step(1);
    }
  });

  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(layout, reduceMotion ? 0 : 80);
  });

  applyFilter("all");
})();
