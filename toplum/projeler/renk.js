Netron.add("renk", "Erişilebilirlik", "Renk Kontrastı",
  "Yazı ve arka plan renklerini WCAG eşiklerine göre karşılaştırın. Daha okunaklı bir renk deneyin.",
  '<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/>',
  ({ $, H, mount }) => {
    const pair = (id, label, color) => `<div><label for="${id}">${label}</label><div class="actions">
      <input type="color" id="${id}Picker" aria-label="${label} seçici" value="${color}">
      <input id="${id}" value="${color}" maxlength="7" spellcheck="false" aria-describedby="format"></div></div>`;
    mount(`<div class="split"><section class="panel">
      ${pair("ink", "Yazı rengi", "#144a40")}${pair("bg", "Zemin rengi", "#dff5e2")}
      <small id="format">Altı basamaklı bir kod girin. Örnek #2468AC</small>
      <div class="actions"><button id="swap" class="alt">Yer değiştir</button>
      <button id="suggest">Siyah veya beyaz seç</button></div></section>
      <section class="panel"><div id="sample"><strong>Aa</strong>Okunur bir metin</div>
      <div role="status" id="rating"></div>
      <small>WCAG 2.2 · Büyük yazı en az 18 punto veya kalın yazıda 14 punto. Yalnızca düz renklerin kontrastı ölçülür.</small></section></div>`);
    const ink = $("ink"), bg = $("bg");
    function draw() {
      const valid = [ink, bg].map(el => {
        const ok = /^#[0-9a-f]{6}$/i.test(el.value);
        el.setAttribute("aria-invalid", String(!ok));
        if (ok) $(el.id + "Picker").value = el.value;
        return ok;
      }).every(Boolean);
      $("sample").hidden = !valid;
      $("suggest").disabled = !valid;
      if (!valid) {
        $("rating").textContent = "Her iki rengi de # ve altı basamakla yazın.";
        return;
      }
      $("sample").style.background = bg.value;
      $("sample").style.color = ink.value;
      const ratio = H.contrast(ink.value, bg.value);
      const result = (label, min, high) => `<p><b>${label}</b> · AA ${ratio >= min ? "geçti" : "kaldı"} · AAA ${ratio >= high ? "geçti" : "kaldı"}</p>`;
      $("rating").innerHTML = `<h2>Kontrast oranı ${(Math.floor(ratio * 100) / 100).toLocaleString("tr-TR")} ∶ 1</h2>
        ${result("Normal", 4.5, 7)}${result("Büyük", 3, 4.5)}`;
    }
    for (const el of [ink, bg]) {
      el.oninput = draw;
      $(el.id + "Picker").oninput = e => { el.value = e.target.value; draw(); };
    }
    $("swap").onclick = () => { [ink.value, bg.value] = [bg.value, ink.value]; draw(); };
    $("suggest").onclick = () => {
      ink.value = H.contrast("#000000", bg.value) >= H.contrast("#ffffff", bg.value) ? "#000000" : "#ffffff";
      draw();
    };
    draw();
  });
