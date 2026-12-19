Netron.add("islem", "Eğitim", "İşlem Atölyesi",
  "Dört işlem çalışma kâğıtları hazırlayın. Cevap anahtarını ayrı bir sayfaya yazdırın.",
  '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M6 8h4M8 6v4m4 2H3m9-9v18m0-9h9m-7-4h4M6 14l4 4m-4 0 4-4m4 1h4m-4 3h4"/>',
  ({ $, mount, H, guard, printButton }) => {
    mount(`<form class="panel controls" id="math"><div class="fields">
      <label>İşlem<select id="op"><option value="karışık">Karışık</option><option value="+">Toplama</option>
      <option value="−">Çıkarma</option><option value="×">Çarpma</option><option value="÷">Bölme</option></select></label>
      <label>Sayı aralığı<select id="limit"><option value="10">1 – 10</option><option value="20">1 – 20</option><option value="100">1 – 100</option></select></label>
      <label>Soru sayısı<select id="total"><option>12</option><option>18</option><option>24</option></select></label>
      <button>Yeni sorular üret</button></div><small>Bölmede aralık bölen ve bölüm için geçerlidir. Sorular kalansız, çıkarma sonuçları sıfır veya pozitiftir.</small></form>
      <section class="panel"><div class="line controls"><label class="check"><input type="checkbox" id="key">Cevap anahtarını ekle</label>${printButton}</div>
      <h2>Çalışma kâğıdı</h2><p>Ad soyad ____________________　 Tarih __________</p>
      <ol class="math" id="questions"></ol>
      <section id="answers" hidden><h2>Cevap anahtarı</h2><ol class="math" id="solutions"></ol></section></section>`);
    function generate() {
      const tasks = H.problems($("op").value, +$("limit").value, +$("total").value);
      $("questions").innerHTML = tasks.map(t => `<li>${t.question} = ____</li>`).join("");
      $("solutions").innerHTML = tasks.map(t => `<li>${t.question} = ${t.answer}</li>`).join("");
    }
    $("key").onchange = () => { $("answers").hidden = !$("key").checked; };
    $("math").onsubmit = guard(generate);
    $("math").onchange = generate;
    generate();
  });
