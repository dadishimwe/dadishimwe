(() => {
  const cloud = document.getElementById("tags");
  if (!cloud) return;

  const search = document.getElementById("tag-search");
  const empty = document.getElementById("tags-empty");
  const sortButtons = document.querySelectorAll(".tags-sort");
  const items = Array.from(cloud.querySelectorAll(".tag-item"));
  const src = cloud.getAttribute("data-tags-src");

  let tagPosts = {};
  let activePreview = null;
  let hoverTimer = null;

  const closePreview = () => {
    if (!activePreview) return;
    activePreview.hidden = true;
    activePreview.replaceChildren();
    activePreview = null;
  };

  const positionPreview = (preview) => {
    preview.style.left = "0";
    preview.style.right = "auto";
    preview.style.top = "calc(100% + 0.35rem)";
    preview.style.bottom = "auto";
    const rect = preview.getBoundingClientRect();
    if (rect.right > window.innerWidth - 8) {
      preview.style.left = "auto";
      preview.style.right = "0";
    }
    if (rect.bottom > window.innerHeight - 8) {
      preview.style.top = "auto";
      preview.style.bottom = "calc(100% + 0.35rem)";
    }
  };

  const openPreview = (item) => {
    const preview = item.querySelector(".tag-preview");
    if (!preview) return;
    const label = item.getAttribute("data-label");
    const posts = tagPosts[label] || [];
    preview.replaceChildren();

    if (!posts.length) {
      const p = document.createElement("p");
      p.className = "tag-preview__empty";
      p.textContent = "No preview posts.";
      preview.appendChild(p);
    } else {
      const ul = document.createElement("ul");
      posts.forEach((post) => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = post.url;
        const title = document.createElement("span");
        title.className = "tag-preview__title";
        title.textContent = post.title;
        const date = document.createElement("span");
        date.className = "tag-preview__date";
        date.textContent = post.date;
        a.append(title, date);
        li.appendChild(a);
        ul.appendChild(li);
      });
      preview.appendChild(ul);
    }

    closePreview();
    preview.hidden = false;
    activePreview = preview;
    positionPreview(preview);
  };

  const applyFilter = () => {
    const q = (search?.value || "").trim().toLowerCase();
    let visible = 0;
    items.forEach((item) => {
      const match = !q || item.getAttribute("data-tag").includes(q);
      item.hidden = !match;
      if (match) visible += 1;
    });
    if (empty) empty.hidden = visible > 0;
    closePreview();
  };

  const applySort = (mode) => {
    const sorted = items.slice().sort((a, b) => {
      if (mode === "count") {
        return (
          Number(b.getAttribute("data-count")) -
            Number(a.getAttribute("data-count")) ||
          a.getAttribute("data-label").localeCompare(b.getAttribute("data-label"))
        );
      }
      return a
        .getAttribute("data-label")
        .localeCompare(b.getAttribute("data-label"));
    });
    sorted.forEach((item) => cloud.appendChild(item));
  };

  sortButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      sortButtons.forEach((b) => b.classList.toggle("is-active", b === btn));
      applySort(btn.getAttribute("data-sort"));
      closePreview();
    });
  });

  search?.addEventListener("input", applyFilter);

  items.forEach((item) => {
    const link = item.querySelector(".tag");
    const preview = item.querySelector(".tag-preview");
    if (!link || !preview) return;

    link.addEventListener("mouseenter", () => {
      clearTimeout(hoverTimer);
      hoverTimer = setTimeout(() => openPreview(item), 120);
    });
    item.addEventListener("mouseleave", () => {
      clearTimeout(hoverTimer);
      closePreview();
    });
    link.addEventListener("focus", () => openPreview(item));
    link.addEventListener("blur", () => {
      setTimeout(() => {
        if (!item.contains(document.activeElement)) closePreview();
      }, 0);
    });
    link.addEventListener(
      "touchstart",
      (e) => {
        if (activePreview === preview) return;
        e.preventDefault();
        openPreview(item);
      },
      { passive: false }
    );
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closePreview();
  });
  document.addEventListener("click", (e) => {
    if (activePreview && !e.target.closest(".tag-item")) closePreview();
  });

  if (src) {
    fetch(src)
      .then((r) => r.json())
      .then((data) => {
        tagPosts = data || {};
      })
      .catch(() => {
        tagPosts = {};
      });
  }
})();
