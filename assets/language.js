(() => {
  const key = "nkuztf-language";
  const root = document.documentElement;
  let language = /^zh/i.test(navigator.language) ? "zh-CN" : "en";
  try {
    const saved = localStorage.getItem(key);
    if (saved === "zh-CN" || saved === "en") language = saved;
  } catch {}
  root.lang = language;
  document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.querySelector("button.lang");
    if (!toggle) return;
    toggle.hidden = false;
    toggle.addEventListener("click", () => {
      root.lang = root.lang === "en" ? "zh-CN" : "en";
      try { localStorage.setItem(key, root.lang); } catch {}
    });
  });
})();
