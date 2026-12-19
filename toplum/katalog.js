"use strict";

(() => {
  const { apps, api } = Netron;
  const { $, H } = api;
  const categories = ["Tümü", ...new Set(apps.map(app => app.category))];
  let selected = categories[0], previous = null;
  const icon = app => `<span class="symbol c${categories.indexOf(app.category)}">
    <svg width="28" height="28" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor"
    stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${app.icon}</svg></span>`;
  const arrow = '<svg class="arrow" width="22" height="22" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M5 19 19 5M6 5h13v13"/></svg>';
  $("info").onclick = () => $("help").showModal();
  $("filters").innerHTML = categories.map(c => `<button>${c}</button>`).join("");
  $("filters").onclick = e => {
    if (e.target.matches("button")) {
      selected = e.target.textContent;
      filter();
    }
  };
  $("query").oninput = filter;
  $("reset").onclick = () => {
    selected = categories[0];
    $("query").value = "";
    filter();
    $("query").focus();
  };
  function filter() {
    const terms = H.fold($("query").value).split(/\s+/);
    for (const b of $("filters").children) b.setAttribute("aria-pressed", b.textContent === selected);
    const list = apps.filter(a => (selected === categories[0] || selected === a.category) &&
        terms.every(term => H.fold([a.title, a.summary, a.category].join(" ")).includes(term)));
    $("count").textContent = `${list.length} araç bulundu.`;
    $("empty").hidden = list.length > 0;
    $("grid").innerHTML = list.map(a => `<a class="card" href="#${a.id}">
      <div class="line">${icon(a)}${arrow}</div><h2>${a.title}</h2><p>${a.summary}</p></a>`).join("");
  }

  function navigate() {
    const app = apps.find(a => a.id === location.hash.slice(1));
    $("home").hidden = !!app;
    $("workspace").hidden = !app;
    $("workspace").replaceChildren();
    document.title = (app?.title ?? "Toplum için araçlar") + " · Netron Labs";
    if (app) {
      previous = app.id;
      $("workspace").innerHTML = `<a href="#anasayfa" class="back">← Tüm araçlar</a>
        <div class="heading">${icon(app)}<div><span class="eyebrow">${app.category}</span>
        <h1 tabindex="-1">${app.title}</h1></div></div>
        <p class="summary">${app.summary}</p><div id="tool"></div>`;
      app.run(api);
      $("workspace").querySelector("h1").focus({ preventScroll: true });
      window.scrollTo(0, 0);
    } else if (previous) {
      document.querySelector(`.card[href="#${previous}"]`)?.focus();
      previous = null;
    }
  }
  filter();
  navigate();
  window.addEventListener("hashchange", navigate);
})();
