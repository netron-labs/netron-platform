Netron.add("kitap", "Dayanışma", "Kitap Döngüsü",
  "Sınıf veya mahalle kitaplığında ödünç verilen kitapları ve iade günlerini takip edin.",
  '<path d="M3 3h5v18H3zM8 5h5v16H8zM13 5l4-1 5 16-5 1zM3 8h5m0 9h5"/>',
  ({ esc, validText, notebook, H, today, dateText, remove }) => {
    notebook({
      key: "kitap",
      hint: "Bu tarayıcıda saklanır. Okur adı yerine bir kod kullanın. İade edildiğinde okur kodu silinir.",
      fields: `<label>Kitap adı<input name="name" maxlength="80" required></label>
        <label>Okur kodu<input name="reader" maxlength="32" required placeholder="K-12"></label>
        <label>İade günü<input type="date" name="date" required></label>`,
      parse: ({ name, reader, date }) => ({ name: name.trim(), reader: reader.trim(), date }),
      validate: r => validText(r.name) && H.validDate(r.date) && (r.returned === true ?
        r.reader === "" : validText(r.reader) && r.reader.length <= 32 && r.returned === undefined),
      adjust: r => ({ ...r, returned: true, reader: "" }),
      render(rows) {
        const open = rows.filter(r => !r.returned);
        const now = today();
        return {
          summary: `${open.length} ödünç · ${open.filter(r => r.date < now).length} gecikmiş`,
          cards: rows.sort((a, b) => Number(!!a.returned) - Number(!!b.returned) || a.date.localeCompare(b.date)).map(r => {
            const left = H.days(now, r.date);
            const due = left === 0 ? "Bugün" : left > 0 ? `${left} gün kaldı` : `${-left} gün gecikti`;
            return `<div class="record"><div><h3>${esc(r.name)}</h3>
              <p>${r.returned ? "İade edildi" : `${esc(r.reader)} · ${dateText(r.date)} · ${due}`}</p></div>
              <div class="actions">${r.returned ? "" : `<button data-id="${r.id}" data-action="return">İade al</button>`}${remove(r)}</div></div>`;
          })
        };
      }
    });
  });
