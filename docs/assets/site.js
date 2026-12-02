// Website Blueprint: the search box and the folding chapter menu.
// Search runs entirely in the browser on search.json from this site. Nothing is sent anywhere.
(() => {
  "use strict";
  const root = document.documentElement.dataset.root || "";

  // Chapter menu: open on wide screens, folded on phones (it stays open if scripts are off).
  const menu = document.querySelector(".menu");
  const narrow = window.matchMedia("(max-width: 900px)");
  const fit = () => { if (menu) menu.open = !narrow.matches; };
  fit();
  narrow.addEventListener("change", fit);

  // Search
  const box = document.querySelector(".search");
  if (!box) return;
  box.hidden = false;
  const input = box.querySelector("input");
  const list = box.querySelector(".results");
  const count = box.querySelector("#search-count");
  let entries = null;

  const load = async () => {
    if (entries) return entries;
    try {
      const res = await fetch(root + "search.json");
      entries = await res.json();
    } catch {
      entries = [];
    }
    return entries;
  };

  const escape = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const mark = (text, terms) => {
    let out = escape(text);
    for (const t of terms) {
      out = out.replace(new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi"), "<mark>$1</mark>");
    }
    return out;
  };
  const snippet = (text, term) => {
    const i = text.toLowerCase().indexOf(term);
    if (i < 0) return text.slice(0, 120) + (text.length > 120 ? "…" : "");
    let start = Math.max(0, i - 50);
    if (start) start = text.indexOf(" ", start) + 1 || start; // begin on a whole word
    return (start ? "…" : "") + text.slice(start, start + 130) + (start + 130 < text.length ? "…" : "");
  };

  const close = () => { list.hidden = true; list.innerHTML = ""; count.textContent = ""; };

  const run = async () => {
    const q = input.value.trim().toLowerCase();
    if (q.length < 2) return close();
    const terms = q.split(/\s+/).filter(Boolean);
    const data = await load();
    const scored = [];
    for (const e of data) {
      const head = e.heading.toLowerCase(), page = e.page.toLowerCase(), body = e.text.toLowerCase();
      if (!terms.every((t) => head.includes(t) || page.includes(t) || body.includes(t))) continue;
      let score = 0;
      for (const t of terms) score += (head.includes(t) ? 6 : 0) + (page.includes(t) ? 3 : 0) + (body.includes(t) ? 1 : 0);
      scored.push([score, e]);
    }
    scored.sort((a, b) => b[0] - a[0]);
    const top = scored.slice(0, 8);
    list.innerHTML = top.length
      ? top.map(([, e]) =>
          `<li><a href="${root}${e.url}"><span class="where">${escape(e.page)}</span>` +
          `<strong>${mark(e.heading, terms)}</strong>` +
          `<span class="snip">${mark(snippet(e.text, terms[0]), terms)}</span></a></li>`).join("")
      : `<li class="empty">Nothing found for “${escape(input.value.trim())}”.</li>`;
    list.hidden = false;
    count.textContent = top.length ? `${top.length} result${top.length === 1 ? "" : "s"}` : "No results";
  };

  input.addEventListener("focus", load, { once: true });
  input.addEventListener("input", run);
  input.addEventListener("keydown", (e) => {
    if (e.key === "Escape") { input.value = ""; close(); }
    if (e.key === "ArrowDown") { const a = list.querySelector("a"); if (a) { e.preventDefault(); a.focus(); } }
  });
  list.addEventListener("keydown", (e) => {
    const links = [...list.querySelectorAll("a")];
    const i = links.indexOf(document.activeElement);
    if (e.key === "ArrowDown" && i < links.length - 1) { e.preventDefault(); links[i + 1].focus(); }
    if (e.key === "ArrowUp") { e.preventDefault(); (i > 0 ? links[i - 1] : input).focus(); }
    if (e.key === "Escape") { input.focus(); input.value = ""; close(); }
  });
  document.addEventListener("click", (e) => { if (!box.contains(e.target)) close(); });
  list.addEventListener("click", (e) => { if (e.target.closest("a")) close(); });
  document.addEventListener("keydown", (e) => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
    if (e.key === "/" && !typing) { e.preventDefault(); input.focus(); }
  });
})();
