"use strict";

// Tarayıcı ve Node testleri aynı işlevleri kullanır.
const Hesap = (() => {
  function fold(text) {
    return text.toLocaleLowerCase("tr").replaceAll("ı", "i")
      .normalize("NFD").replace(/\p{M}/gu, "").trim();
  }

  function days(from, to) {
    return (Date.parse(to) - Date.parse(from)) / 86400000;
  }

  function validDate(s) {
    if (typeof s !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(s) || s.startsWith("0000")) return false;
    return Number.isFinite(Date.parse(s)) && new Date(s).toISOString().slice(0, 10) === s;
  }

  function contrast(a, b) {
    function light(hex) {
      if (!/^#[a-f0-9]{6}$/i.test(hex)) throw Error("Altı basamaklı renk kodu girin.");
      const [r, g, b] = hex.slice(1).match(/../g).map(pair => {
        const x = parseInt(pair, 16) / 255;
        return x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4;
      });
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }
    const x = light(a), y = light(b);
    return (Math.max(x, y) + .05) / (Math.min(x, y) + .05);
  }

  function uniqueLines(text) {
    const items = text.split(/\r?\n/).map(s => s.trim()).filter(Boolean);
    if (!items.length) throw Error("En az bir satır girin.");
    if (items.length > 300 || items.some(s => s.length > 80)) throw Error("En fazla 300 satır ve satır başına 80 karakter kullanın.");
    if (new Set(items.map(x => x.toLocaleLowerCase("tr"))).size !== items.length) {
      throw Error("Her satır farklı olmalı. Aynı isimler için ayrı kodlar kullanın.");
    }
    return items;
  }

  // Her turda en az görev alan kişiyi seç. Eşitlikte en uzun süredir bekleyen öncelikli.
  function schedule(people, slots, size, blocked) {
    const counts = people.map(() => 0), last = people.map(() => -1);
    const plan = slots.map((slot, i) => {
      const candidates = people.map((_, n) => n)
        .filter(n => !blocked.has(`${i}-${n}`))
        .sort((a, b) => counts[a] - counts[b] || last[a] - last[b] || a - b)
        .slice(0, size);
      candidates.forEach(n => { counts[n]++; last[n] = i; });
      return { slot, assigned: candidates.map(n => people[n]), missing: size - candidates.length };
    });
    return { plan, counts };
  }

  function shuffle(items) {
    const shuffled = [...items];
    for (let i = items.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
  }

  function groups(items, count) {
    if (!Number.isInteger(count) || count < 1 || count > items.length) throw Error("Grup sayısı kişi sayısını aşamaz.");
    const teams = Array.from({ length: count }, () => []);
    shuffle(items).forEach((item, i) => teams[i % count].push(item));
    return teams;
  }

  function problems(op, limit, total) {
    const rand = () => 1 + Math.floor(Math.random() * limit);
    return Array.from({ length: total }, () => {
      let a = rand(), b = rand();
      const symbol = op === "karışık" ? "+−×÷"[Math.floor(Math.random() * 4)] : op;
      if (symbol === "−" && b > a) [a, b] = [b, a];
      if (symbol === "÷") a *= b;
      const answer = { "+": a + b, "−": a - b, "×": a * b, "÷": a / b }[symbol];
      return { question: `${a} ${symbol} ${b}`, answer };
    });
  }

  function decimal(s) {
    const value = String(s).trim().replace(",", ".");
    if (!/^\d+(?:\.\d{1,4})?$/.test(value) || Number(value) <= 0 || Number(value) > 1000000)
      throw Error("0 ile 1.000.000 arasında pozitif bir sayı girin. En fazla dört ondalık basamak kullanın.");
    return Number(value);
  }

  function scale(text, before, after) {
    const rows = text.split(/\r?\n/).map(s => s.trim()).filter(Boolean);
    if (!rows.length) throw Error("En az bir malzeme ekleyin.");
    return rows.map((line, i) => {
      const match = line.match(/^(\d+(?:[.,]\d+|\/\d+)?)\s+(.+)$/);
      if (!match) throw Error(`${i + 1}. malzemeyi “1,5 su bardağı un” biçiminde yazın.`);
      const [n, d = "1"] = match[1].split("/");
      return { item: match[2], quantity: decimal(n) / decimal(d) * after / before };
    });
  }

  function deck(text) {
    const rows = text.split(/\r?\n/).map(s => s.trim()).filter(Boolean);
    if (!rows.length) throw Error("En az bir kart girin.");
    return rows.map((line, i) => {
      const parts = line.split("|").map(p => p.trim());
      if (parts.length !== 2 || !parts[0] || !parts[1]) throw Error(`${i + 1}. kartta soruyu ve yanıtı tek bir | ile ayırın.`);
      return parts;
    });
  }

  function compare(items) {
    const units = { g: ["kg", .001], kg: ["kg", 1], ml: ["L", .001], L: ["L", 1], adet: ["adet", 1] };
    const ranked = items.map(({ name, price, amount, unit }) => {
      const [basis, factor] = units[unit];
      if (basis === "adet" && !Number.isInteger(decimal(amount))) throw Error("Adet için tam sayı girin.");
      return { name, basis, cost: decimal(price) / (decimal(amount) * factor) };
    });
    if (new Set(ranked.map(x => x.basis)).size > 1) throw Error("Yalnızca aynı tür birimleri karşılaştırın. Örneğin g ve kg.");
    return ranked.sort((a, b) => a.cost - b.cost);
  }

  return { fold, validDate, days, contrast, uniqueLines, schedule, shuffle, groups, problems, scale, deck, compare };
})();
if (typeof module !== "undefined") module.exports = Hesap;
