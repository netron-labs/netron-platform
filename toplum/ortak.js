"use strict";

const Netron = (() => {
  const apps = [];
  const add = (id, category, title, summary, icon, run) => apps.push({ id, category, title, summary, icon, run });
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const number = n => n.toLocaleString("tr-TR", { maximumFractionDigits: 4 });
  const today = () => {
    const now = new Date();
    return new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  };
  const dateText = date => date.split("-").reverse().join(".");
  const validText = s => typeof s === "string" && !!s.trim() && s.length <= 80;
  const printButton = '<button type="button" class="alt" data-print>Yazdır / PDF</button>';

  function download(file, data, type = "text/plain") {
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([data], { type: type + ";charset=utf-8" }));
    link.download = file;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 5000);
  }

  function mount(html) {
    $("tool").innerHTML = html + '<p class="error" id="error" role="alert"></p>';
    $("tool").querySelectorAll("[data-print]").forEach(b => b.onclick = () => window.print());
  }

  function guard(fn) {
    return event => {
      event?.preventDefault();
      $("error").textContent = "";
      try { fn(event); } catch (e) { $("error").textContent = e.message; }
    };
  }

  // Üç defter tek bir yedekleme, doğrulama ve depolama yolunu paylaşır.
  function notebook({ key, fields, parse, validate, render, adjust, hint }) {
    const storageKey = "netron.toplum.v1." + key;
    mount(`<form class="panel controls" id="entry" autocomplete="off">
      <h2>Yeni kayıt</h2><div class="fields">${fields}<button>Ekle</button></div>
      <small>${hint}</small></form>
      <p role="status" id="storage"></p>
      <section class="panel"><div class="line"><h2 id="summary"></h2>
      <div class="actions"><button class="alt" id="save">Yedekle</button>
      <button class="alt" id="load">Yedek aç</button>${printButton}</div></div>
      <input hidden type="file" id="json" accept=".json,application/json">
      <p class="note" id="notice" role="status"></p>
      <div id="items"></div></section>`);
    let rows = [], writable = true, saved = null;
    const decode = raw => {
      const data = JSON.parse(raw);
      if (data?.key !== storageKey || !Array.isArray(data.rows) || data.rows.length > 1000 ||
          !data.rows.every(x => x && typeof x === "object" && validate(x))) throw Error("Geçersiz yedek.");
      return data.rows;
    };
    const encode = () => JSON.stringify({ key: storageKey, rows }, null, 2);
    try {
      saved = localStorage.getItem(storageKey);
      if (saved !== null) rows = decode(saved);
    } catch {
      writable = false;
    }

    function draw(message = "") {
      $("storage").textContent = writable ? "" : "Tarayıcı kaydı değişti veya kullanılamıyor. Bu oturumdaki değişiklikleri dosyaya yedekleyin.";
      $("notice").textContent = message;
      const { summary, cards } = render(rows.map((row, id) => ({ ...row, id })));
      $("summary").textContent = summary;
      $("items").innerHTML = cards.join("") || '<p class="note">Henüz kayıt yok. İlk kaydı ekleyin veya bir yedek açın.</p>';
      $("save").disabled = rows.length === 0;
    }

    function update(next, message) {
      rows = next;
      if (writable) {
        try {
          // Başka bir sekmenin daha yeni listesini ezme.
          if (localStorage.getItem(storageKey) !== saved) {
            writable = false;
          } else {
            saved = encode();
            localStorage.setItem(storageKey, saved);
          }
        } catch { writable = false; }
      }
      draw(message);
    }
    $("entry").onsubmit = guard(() => {
      const row = parse(Object.fromEntries(new FormData($("entry"))));
      if (!validate(row)) throw Error("Alanları kontrol edin. Boşluklardan oluşan metin kullanmayın.");
      if (rows.length >= 1000) throw Error("En fazla 1.000 kayıt eklenebilir.");
      update([...rows, row], "Kayıt eklendi.");
      $("entry").reset();
      $("entry").elements[0].focus();
    });
    $("items").onclick = guard(event => {
      const button = event.target.closest("button[data-id]");
      if (!button) return;
      const id = Number(button.dataset.id);
      if (button.dataset.action === "remove") {
        if (confirm(`“${rows[id].name}” kaydı kaldırılsın mı?`))
          update(rows.filter((_, i) => i !== id), "Kayıt kaldırıldı.");
      } else {
        const next = adjust(rows[id], button.dataset.action, id);
        if (!validate(next)) throw Error("Geçerli bir miktar girin.");
        update(rows.map((x, i) => i === id ? next : x), "Kayıt güncellendi.");
        $("items").querySelector(`button[data-id="${id}"]:not(:disabled)`)?.focus();
      }
    });
    $("save").onclick = () => download(`${key}-${today()}.json`, encode(), "application/json");
    $("load").onclick = () => $("json").click();
    const input = $("json"), notice = $("notice");
    input.onchange = async () => {
      const file = input.files[0];
      input.value = "";
      if (!file) return;
      try {
        if (file.size > 2000000) throw Error();
        const next = decode(await file.text());
        if (!input.isConnected) return;
        if (rows.length && !confirm(`Bu listedeki ${rows.length} kaydın yerini yedekteki ${next.length} kayıt alacak. Devam edilsin mi?`)) return;
        update(next, "Yedek açıldı.");
      } catch {
        notice.textContent = "Dosya açılamadı. Bu araca ait, 2 MB'tan küçük bir JSON yedeği seçin.";
      }
    };
    draw();
  }

  const remove = row => `<button class="quiet" data-id="${row.id}" data-action="remove" aria-label="${esc(row.name)} kaydını kaldır">Kaldır</button>`;
  const api = { $, esc, number, today, dateText, validText, printButton, download, mount, guard, notebook, remove, H: Hesap };
  return { apps, add, api };
})();
