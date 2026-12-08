(() => {
  const chips = document.querySelectorAll("#project-filters [data-filter]");
  const items = document.querySelectorAll("#project-grid .project-grid__item");
  if (!chips.length || !items.length) return;

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const filter = chip.getAttribute("data-filter");
      chips.forEach((c) => c.classList.toggle("is-active", c === chip));
      items.forEach((item) => {
        const status = item.getAttribute("data-status") || "";
        const category = item.getAttribute("data-category") || "";
        const show =
          filter === "all" || status === filter || category === filter;
        item.hidden = !show;
      });
    });
  });
})();
