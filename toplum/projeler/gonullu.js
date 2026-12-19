Netron.add("gonullu", "Dayanışma", "Gönüllü Çizelgesi",
  "Uygun olmayan saatleri işaretleyin, vardiyaları paylaştırın ve boş kalan görevleri görün.",
  '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M7 3v4M17 3v4M8 15l3 3 5-5"/>',
  ({ $, H, mount, esc, guard, printButton, download }) => {
    mount(`<form class="panel controls" id="setup">
      <h2>1. Ekibi ve vardiyaları yazın</h2><p>Her satıra ayrı bir kayıt yazın. En fazla 50 gönüllü ve 30 vardiya kullanın.</p>
      <div class="fields"><label>Gönüllü kodları<textarea id="people" rows="4" maxlength="4100" required>G01
G02
G03</textarea></label>
      <label>Vardiyalar<textarea id="slots" rows="4" maxlength="2500" required>Cumartesi sabah
Cumartesi öğle
Pazar sabah</textarea></label>
      <label>Vardiya başına kişi<input type="number" min="1" max="50" value="2" required id="size"></label>
      <button>Uygunluğu düzenle</button></div></form>
      <form class="panel controls" id="availability" hidden><h2>2. Uygun olmayan zamanları işaretleyin</h2>
      <p>İşaretli kişilere o vardiyada görev verilmez.</p><div id="matrix" tabindex="0" role="region" aria-label="Uygunluk tablosu"></div>
      <button>Çizelgeyi oluştur</button></form>
      <section class="panel" id="plan" hidden><div class="line"><h2>Görev dağılımı</h2>
      <div class="actions"><button id="export">Metni indir</button>${printButton}</div></div>
      <div id="list" role="status"></div>
      <small>Her vardiyada, uygun kişilerden o ana kadar en az görev alanlar seçilir. Eşitlikte en uzun süredir bekleyen kişi önceliklidir. Çakışan saatleri ayrıca kontrol edin.</small></section>`);
    let people, slots;
    $("setup").oninput = () => { $("availability").hidden = $("plan").hidden = true; };
    $("setup").onsubmit = guard(() => {
      people = H.uniqueLines($("people").value);
      slots = H.uniqueLines($("slots").value);
      if (people.length > 50 || slots.length > 30) throw Error("En fazla 50 gönüllü ve 30 vardiya girin.");
      $("matrix").innerHTML = `<table><thead><tr><th scope="col">Vardiya</th>
        ${people.map(p => `<th scope="col">${esc(p)}</th>`).join("")}</tr></thead>
        <tbody>${slots.map((s, i) => `<tr><th scope="row">${esc(s)}</th>${people.map((p, n) =>
          `<td><input type="checkbox" aria-label="${esc(p)} · ${esc(s)} uygun değil" value="${i}-${n}"></td>`).join("")}</tr>`).join("")}</tbody></table>`;
      $("availability").hidden = false;
      $("plan").hidden = true;
      $("matrix").focus();
    });
    $("availability").onchange = () => { $("plan").hidden = true; };
    $("availability").onsubmit = guard(() => {
      const blocked = new Set([...$("matrix").querySelectorAll(":checked")].map(c => c.value));
      const { plan, counts } = H.schedule(people, slots, +$("size").value, blocked);
      const lines = plan.map(r => `${r.slot} — ${r.assigned.join(", ") || "Kimse uygun değil"}${r.missing ? ` · ${r.missing} kişi eksik` : ""}`);
      const totals = people.map((p, i) => `${p} (${counts[i]})`).join(", ");
      $("list").innerHTML = lines.map(x => `<p>${esc(x)}</p>`).join("") + `<h3>Görev sayıları</h3><p>${esc(totals)}</p>`;
      $("export").onclick = () => download("gonullu.txt", lines.join("\n") + "\n\nGörev sayıları\n" + totals);
      $("plan").hidden = false;
      $("plan").scrollIntoView({ block: "nearest" });
    });
  });
