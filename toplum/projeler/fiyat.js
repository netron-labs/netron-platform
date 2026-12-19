Netron.add("fiyat", "Günlük yaşam", "Birim Fiyat",
  "Farklı boy paketlerin kilogram, litre veya adet başına fiyatını karşılaştırın.",
  '<path d="M3 3h9l10 10-9 9L3 12z"/><circle cx="8" cy="8" r="1.5"/><path d="m12 16 4-4"/>',
  ({ $, mount, H, esc, guard, printButton }) => {
    mount(`<form class="panel controls" id="prices">
      <h2>Paketleri karşılaştırın</h2>
      <p>Toplam paket fiyatını ve miktarını girin. Ondalık sayıları virgülle yazın, binlik ayırıcı kullanmayın.</p>
      <div id="packages"></div><div class="actions"><button class="alt" type="button" id="more">Paket ekle</button><button>Karşılaştır</button></div></form>
      <section class="panel" hidden id="result"><div class="line"><h2>Birim fiyat sıralaması</h2>${printButton}</div>
      <div id="order" role="status"></div><small>Sıralama yuvarlanmamış değerlere dayanır. Görünen tutarlar yaklaşık değerlerdir.</small></section>`);
    let serial = 0;
    const packs = $("packages");
    function refresh() {
      $("result").hidden = true;
      $("more").disabled = packs.children.length >= 10;
      packs.querySelectorAll("button").forEach(b => { b.disabled = packs.children.length <= 2; });
    }
    function add() {
      const row = document.createElement("div");
      row.className = "fields package";
      row.innerHTML = `<label>Paket adı<input maxlength="50" value="Paket ${++serial}" required></label>
        <label>Fiyat (TL)<input inputmode="decimal" placeholder="60" required></label>
        <label>Miktar<input inputmode="decimal" placeholder="500" required></label>
        <label>Birim<select><option>g</option><option>kg</option><option>ml</option><option>L</option><option>adet</option></select></label>
        <button type="button" class="quiet">Kaldır</button>`;
      packs.append(row);
      row.querySelector("button").onclick = () => { row.remove(); refresh(); };
      refresh();
    }
    add();
    add();
    $("more").onclick = add;
    $("prices").oninput = refresh;
    $("prices").onsubmit = guard(() => {
      const ranked = H.compare([...packs.children].map(row => {
        const [name, price, amount, unit] = [...row.querySelectorAll("input,select")].map(el => el.value.trim());
        if (!name) throw Error("Paket adı girin.");
        return { name, price, amount, unit };
      }));
      const format = new Intl.NumberFormat("tr-TR", { minimumFractionDigits: 2, maximumFractionDigits: 6 });
      $("order").innerHTML = ranked.map((r, i) => `<div class="record"><h3>${i + 1}. ${esc(r.name)}</h3>
        <span>${r.cost < .000001 ? "0,000001'den az" : format.format(r.cost)} TL / ${r.basis}</span></div>`).join("");
      $("result").hidden = false;
    });
  });
