Netron.add("grup", "Eğitim", "Grup Kur",
  "Sınıfı veya atölye katılımcılarını rastgele ve dengeli büyüklükte gruplara ayırın.",
  '<circle cx="8" cy="8" r="4"/><path d="M2 20v-2a6 6 0 0 1 12 0v2M15 5a4 4 0 0 1 0 7m2 2a6 6 0 0 1 5 6"/>',
  ({ $, H, mount, esc, guard, printButton, download }) => {
    mount(`<div class="split"><form class="panel controls" id="group">
      <label>Katılımcı kodları<textarea id="roster" maxlength="24500" rows="9" required placeholder="Ö01&#10;Ö02&#10;Ö03"></textarea></label>
      <small>Her satıra ayrı bir kod yazın. En fazla 300 kişi ekleyebilirsiniz.</small>
      <label>Grup sayısı<input type="number" min="1" max="300" required value="2" id="teams"></label>
      <button>Karıştır ve dağıt</button></form>
      <section class="panel"><h2>Gruplar</h2><div id="result" role="status">Gruplar arasındaki kişi farkı en fazla bir olur.</div>
      <div class="actions" id="exports" hidden><button id="export">Metni indir</button>${printButton}</div></section></div>`);
    $("group").oninput = () => { $("exports").hidden = true; $("result").textContent = "Yeni bir dağılım oluşturun."; };
    $("group").onsubmit = guard(() => {
      const teams = H.groups(H.uniqueLines($("roster").value), +$("teams").value);
      const lines = teams.map((t, i) => `${i + 1}. grup (${t.length} kişi) — ${t.join(", ")}`);
      $("result").innerHTML = lines.map(line => `<p>${esc(line)}</p>`).join("");
      $("exports").hidden = false;
      $("export").onclick = () => download("gruplar.txt", lines.join("\n"));
    });
  });
