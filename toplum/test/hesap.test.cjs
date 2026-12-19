const test = require("node:test");
const assert = require("node:assert/strict");
const H = require("../hesap.js");

test("Arama Türkçe ve ASCII klavyelerle çalışır", () => {
  assert.equal(H.fold(" İHTİYAÇ IŞIK "), "ihtiyac isik");
  assert.equal(H.fold("Gönüllü Çizelgesi"), "gonullu cizelgesi");
});

test("Tarih doğrulaması takvim taşmalarını reddeder", () => {
  assert.ok(H.validDate("2024-02-29"));
  for (const d of ["2025-02-29", "2024-15-02", "0000-01-01", "2025-01-01x", null])
    assert.equal(H.validDate(d), false);
  assert.equal(H.days("2024-02-28", "2024-03-01"), 2);
  assert.equal(H.days("2025-01-01", "2024-12-31"), -1);
});

test("Kontrast oranı simetriktir ve eşik öncesinde yuvarlanmaz", () => {
  assert.equal(H.contrast("#ffffff", "#000000"), 21);
  assert.equal(H.contrast("#abcdef", "#abcdef"), 1);
  assert.ok(H.contrast("#777777", "#ffffff") < 4.5);
  assert.ok(H.contrast("#ffffff", "#767676") >= 4.5);
  assert.throws(() => H.contrast("red", "#fff"));
});

test("Tekrarlı veya boş katılımcı listesi reddedilir", () => {
  assert.deepEqual(H.uniqueLines(" G1 \r\n G2\n\n"), ["G1", "G2"]);
  assert.throws(() => H.uniqueLines("eren\n EREN"));
  assert.throws(() => H.uniqueLines("\n  "));
});

test("Uygun olmayan kişiler atanmaz, eksik yerler korunur", () => {
  const { plan, counts } = H.schedule(["A", "B", "C"], ["1", "2", "3"], 2, new Set(["0-1", "0-2", "2-0"]));
  assert.deepEqual(plan.map(x => x.assigned), [["A"], ["B", "C"], ["B", "C"]]);
  assert.deepEqual(plan.map(x => x.missing), [1, 0, 0]);
  assert.deepEqual(counts, [1, 2, 2]);
});

test("Uygunluk eşitken görev sayılarının farkı en fazla birdir", () => {
  const { counts, plan } = H.schedule(["A", "B", "C", "D", "E"], Array(17).fill("x"), 3, new Set());
  assert.equal(counts.reduce((a, b) => a + b), 51);
  assert.ok(Math.max(...counts) - Math.min(...counts) <= 1);
  assert.ok(plan.every(r => new Set(r.assigned).size === 3));
});

test("Gruplama kimseyi kaybetmez veya tekrarlamaz", () => {
  const people = Array.from({ length: 31 }, (_, i) => i);
  for (let count = 1; count <= people.length; count++) {
    const teams = H.groups(people, count);
    assert.deepEqual(teams.flat().sort((a,b) => a-b), people);
    assert.ok(teams[0].length - teams.at(-1).length <= 1);
  }
  assert.throws(() => H.groups(people, 32));
});

test("Çalışma kâğıtlarında negatif sonuç ve kalan yoktur", () => {
  for (const op of ["+", "−", "×", "÷", "karışık"]) {
    const tasks = H.problems(op, 100, 100);
    assert.equal(tasks.length, 100);
    for (const { question, answer } of tasks) {
      const [a, sign, b] = question.split(" ");
      assert.ok(Number.isInteger(answer) && answer >= 0);
      assert.equal(answer, { "+": +a + +b, "−": a-b, "×": a*b, "÷": a/b }[sign]);
    }
  }
});

test("Kesir ve ondalık içeren tarifler ölçeklenir", () => {
  assert.deepEqual(H.scale("1/2 bardak su\n1,5 kg un", 2, 3), [
    { quantity: .75, item: "bardak su" }, { quantity: 2.25, item: "kg un" }
  ]);
  assert.throws(() => H.scale("1/0 bardak su", 2, 3));
  assert.throws(() => H.scale("bir avuç pirinç", 2, 3));
});

test("Kartlar eşleşir, eksik yüzler reddedilir", () => {
  assert.deepEqual(H.deck("soru | yanıt \n\n a|b"), [["soru", "yanıt"], ["a","b"]]);
  for (const bad of ["", "a| ", "x|y|z", "a"]) assert.throws(() => H.deck(bad));
});

test("Birim fiyatlar ortak ölçüye çevrilir", () => {
  const pair = H.compare([{name:"A",price:"52,50",amount:500,unit:"g"}, {name:"B",price:100,amount:1,unit:"kg"}]);
  assert.deepEqual(pair.map(x=>x.cost), [100,105]);
  assert.equal(pair[0].name, "B");
  assert.equal(H.compare([{price:10, amount:200, unit:"ml"}])[0].cost, 50);
});

test("Karışık birimler, sıfır miktar ve kesirli adet geçersizdir", () => {
  const x = {price:10, amount:1, unit:"kg"};
  assert.throws(() => H.compare([x, {...x, unit:"L"}]));
  assert.throws(() => H.compare([{...x,amount:0}]));
  assert.throws(() => H.compare([{...x,unit:"adet",amount:"1,5"}]));
});
