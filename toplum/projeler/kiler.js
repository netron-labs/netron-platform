Netron.add("kiler", "Günlük yaşam", "Kiler Takibi",
  "Ürünleri etiketteki tarihe göre sıralayın. Kullandığınız paketleri stoktan düşün.",
  '<path d="M6 3h12v4H6zM7 7q0 2-2 4v8a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-8q-2-2-2-4M5 12h14M5 17h14"/>',
  ({ esc, validText, notebook, H, today, dateText, remove }) => {
    notebook({
      key: "kiler",
      hint: "Bu tarayıcıda saklanır. Tarih takibi ürünün tüketime uygunluğunu değerlendirmez.",
      fields: `<label>Ürün<input name="name" maxlength="80" required placeholder="Mercimek"></label>
        <label>Paket sayısı<input name="amount" type="number" min="1" max="9999" value="1" required></label>
        <label>Etiketteki tarih<input name="date" type="date" required></label>`,
      parse: ({ name, amount, date }) => ({ name: name.trim(), amount: +amount, date }),
      validate: r => validText(r.name) && H.validDate(r.date) && Number.isInteger(r.amount) && r.amount >= 0 && r.amount <= 9999,
      adjust: (r, action) => ({ ...r, amount: r.amount + (action === "use" ? -1 : 1) }),
      render(rows) {
        const now = today();
        return {
          summary: `Stokta ${rows.reduce((total, r) => total + r.amount, 0)} paket`,
          cards: rows.sort((a, b) => Number(!a.amount) - Number(!b.amount) || a.date.localeCompare(b.date)).map(r => {
            const n = H.days(now, r.date);
            const label = !r.amount ? "Tükendi" : n < 0 ? "Tarih geçti" : n === 0 ? "Bugün" : `${n} gün kaldı`;
            return `<div class="record"><div><h3>${esc(r.name)} · ${r.amount} paket</h3>
              <p>${dateText(r.date)} · ${label}</p></div><div class="actions">
              <button data-id="${r.id}" data-action="use" ${!r.amount ? "disabled" : ""}>1 paket düş</button>
              <button data-id="${r.id}" data-action="plus" class="alt" ${r.amount >= 9999 ? "disabled" : ""}>1 ekle</button>${remove(r)}</div></div>`;
          })
        };
      }
    });
  });
