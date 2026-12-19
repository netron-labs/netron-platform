Netron.add("okuma", "Erişilebilirlik", "Rahat Oku",
  "Metnin yazı boyutunu, satır aralığını ve zeminini değiştirin. İsterseniz tek paragrafa odaklanın.",
  '<path d="M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14M5 9l4 1M5 13l4 1M19 9l-4 1M19 13l-4 1"/>',
  ({ $, mount, printButton }) => {
    mount(`<div class="split"><section class="panel controls">
      <label>Okunacak metin<textarea id="copy" rows="6" maxlength="100000" placeholder="Metninizi buraya yapıştırın."></textarea></label>
      <label>Yazı boyutu <output id="sizeText"></output><input id="size" type="range" min="16" max="48" value="24"></label>
      <label>Satır aralığı <output id="gapText"></output><input type="range" id="gap" min="1.3" max="2.5" step="0.1" value="1.8"></label>
      <label>Zemin<select id="paper"><option value="cream">Krem</option><option value="white">Beyaz</option><option value="dark">Gece</option></select></label>
      <label class="check"><input type="checkbox" id="focus">Tek paragraf göster</label>${printButton}</section>
      <section class="panel" id="sheet"><div id="steps" hidden><div class="line">
      <button id="prev" class="alt">Önceki</button><span id="page" role="status"></span><button id="next" class="alt">Sonraki</button></div></div>
      <div id="reading" dir="auto"></div></section></div>`);
    let index = 0;
    function draw() {
      const lines = $("copy").value.split(/\n+/).map(x => x.trim()).filter(Boolean);
      const single = $("focus").checked && lines.length > 0;
      $("sheet").className = "panel " + $("paper").value;
      $("reading").style.fontSize = $("sizeText").textContent = $("size").value + "px";
      $("reading").style.lineHeight = $("gap").value;
      $("gapText").textContent = $("gap").value.replace(".", ",");
      $("steps").hidden = !single;
      $("page").textContent = `${index + 1} / ${lines.length}`;
      $("prev").disabled = index === 0;
      $("next").disabled = index >= lines.length - 1;
      $("reading").textContent = single ? lines[index] : lines.join("\n\n") ||
        "Bu bir örnek metin. Yazı boyutunu ve satır aralığını size uygun şekilde ayarlayın.";
    }
    for (const id of ["copy", "size", "gap", "paper", "focus"]) {
      $(id).oninput = () => { if (id === "copy") index = 0; draw(); };
    }
    $("prev").onclick = () => { index--; draw(); };
    $("next").onclick = () => { index++; draw(); };
    draw();
  });
