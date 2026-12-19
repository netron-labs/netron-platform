Netron.add("sofra", "Günlük yaşam", "Sofra Ölçeği",
  "Tarifteki malzeme miktarlarını evdeki veya ortak sofradaki kişi sayısına uyarlayın.",
  '<path d="M2 11h20a10 10 0 0 1-20 0ZM7 21h10M8 8c3-3-3-3 0-6m8 6c3-3-3-3 0-6"/>',
  ({ $, mount, guard, H, number, esc, printButton, download }) => {
    mount(`<div class="split"><form class="panel controls" id="recipe">
      <div class="fields"><label>Tarif kaç kişilik?<input required type="number" id="from" min="1" max="10000" value="4"></label>
      <label>Kaç kişi olacak?<input required type="number" id="to" min="1" max="10000" value="10"></label></div>
      <label>Malzemeler<textarea rows="6" id="ingredients" maxlength="20000" required>2 su bardağı pirinç
3 su bardağı su
1/2 çay bardağı yağ</textarea></label>
      <small>Her satıra önce miktarı, sonra birim ve malzemeyi yazın. 1,5 veya 1/2 gibi değerler kullanabilirsiniz.</small>
      <button>Ölçekle</button></form>
      <section class="panel"><div id="scaled" role="status"></div>
      <div class="actions" id="outputs"><button id="export">Listeyi indir</button>${printButton}</div>
      <small>Miktarlar kişi sayısıyla orantılı hesaplanır. Baharat ve su miktarını tarife göre kontrol edin.</small></section></div>`);
    function scale() {
      const to = +$("to").value;
      const lines = H.scale($("ingredients").value, +$("from").value, to)
        .map(r => `${r.quantity < .0001 ? "0,0001'den az" : number(r.quantity)} ${r.item}`);
      const title = `${to} kişilik malzemeler`;
      $("scaled").innerHTML = `<h2>${title}</h2>` + lines.map(x => `<p>${esc(x)}</p>`).join("");
      $("outputs").hidden = false;
      $("export").onclick = () => download("sofra.txt", [title, ...lines].join("\n"));
    }
    $("recipe").oninput = () => { $("outputs").hidden = true; $("scaled").textContent = "Yeni liste için Ölçekle düğmesine basın."; };
    $("recipe").onsubmit = guard(scale);
    scale();
  });
