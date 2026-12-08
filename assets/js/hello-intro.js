(() => {
  const KEY = "dadishimwe-hello-intro";
  const TEXT = "< hello world! />";
  const el = document.getElementById("hello-intro");
  const textEl = document.getElementById("hello-intro-text");
  const skipBtn = document.getElementById("hello-intro-skip");
  if (!el || !textEl || el.dataset.armed !== "1") return;

  let i = 0;
  let timer = null;
  let closing = false;

  const markSeen = () => {
    try {
      sessionStorage.setItem(KEY, "1");
    } catch (e) {
      /* ignore */
    }
  };

  const unlock = () => {
    document.documentElement.classList.remove("hello-intro-open");
    el.hidden = true;
    el.setAttribute("aria-hidden", "true");
    el.dataset.armed = "0";
  };

  const finish = () => {
    if (closing) return;
    closing = true;
    if (timer) clearInterval(timer);
    markSeen();
    el.classList.add("is-done");
    window.setTimeout(unlock, 420);
  };

  const typeNext = () => {
    if (i >= TEXT.length) {
      clearInterval(timer);
      timer = null;
      window.setTimeout(finish, 700);
      return;
    }
    textEl.textContent = TEXT.slice(0, ++i);
  };

  const start = () => {
    textEl.textContent = "";
    skipBtn.focus({ preventScroll: true });
    timer = window.setInterval(typeNext, 55);
  };

  skipBtn.addEventListener("click", finish);
  el.addEventListener("click", (event) => {
    if (event.target === el) finish();
  });
  document.addEventListener("keydown", (event) => {
    if (el.hidden) return;
    if (event.key === "Escape" || event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      finish();
    }
  });

  start();
})();
