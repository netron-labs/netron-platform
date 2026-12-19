Netron.add("ihtiyac", "Dayanışma", "İhtiyaç Panosu",
  "Bir yardım kampanyasında nelerin toplandığını ve ne kadar eksik kaldığını görün.",
  '<path d="M3 8h18v13H3zM2 8V5h20v3M9 12h6M7 5V3h10v2"/>',
  ({ $, esc, validText, notebook, remove }) => {
    notebook({
      key: "ihtiyac",
      hint: "Bu tarayıcıda saklanır. Miktarları aynı kalem için aynı birimle girin.",
      fields: `<label>İhtiyaç ve birim<input name="name" placeholder="Defter (adet)" required maxlength="80"></label>
        <label>Hedef<input type="number" min="1" max="999999" name="goal" required></label>
        <label>Toplanan<input type="number" min="0" max="999999" name="got" value="0" required></label>`,
      parse({ name, goal, got }) {
        if (+got > +goal) throw Error("Toplanan miktar hedefi aşamaz.");
        return { name: name.trim(), goal: +goal, got: +got };
      },
      validate: r => validText(r.name) && Number.isInteger(r.goal) && r.goal > 0 && r.goal <= 999999 &&
        Number.isInteger(r.got) && r.got >= 0 && r.got <= r.goal,
      adjust(r, action, id) {
        const n = $("amount-" + id).valueAsNumber;
        if (!Number.isInteger(n) || n <= 0) throw Error("Pozitif bir tam sayı girin.");
        const got = r.got + (action === "add" ? n : -n);
        if (got > r.goal || got < 0) throw Error("Toplam sıfırın altına inemez veya hedefi aşamaz.");
        return { ...r, got };
      },
      render(rows) {
        const done = rows.filter(r => r.got === r.goal).length;
        return {
          summary: `${done} / ${rows.length} kalem tamamlandı`,
          cards: rows.map(r => `<div class="record">
            <div><h3>${esc(r.name)}</h3><progress aria-label="${esc(r.name)}" value="${r.got}" max="${r.goal}"></progress>
            <p>${r.got} / ${r.goal} · ${r.goal === r.got ? "Tamamlandı" : `Eksik miktar ${r.goal - r.got}`}</p></div>
            <div class="actions"><input type="number" class="short" id="amount-${r.id}" aria-label="${esc(r.name)} değişim miktarı" min="1" value="1">
            <button data-id="${r.id}" data-action="add" ${r.got === r.goal ? "disabled" : ""}>Artır</button>
            <button data-id="${r.id}" class="alt" data-action="subtract" ${!r.got ? "disabled" : ""}>Azalt</button>${remove(r)}</div></div>`)
        };
      }
    });
  });
