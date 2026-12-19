Netron.add("kart", "Eğitim", "Çalışma Kartları",
  "Kendi soru ve yanıtlarınızla çalışın. Zorlandığınız kartları ayrı bir turda tekrarlayın.",
  '<rect x="7" y="7" width="14" height="14" rx="2"/><path d="M17 4V3H3v14h1M11 12h6m-6 4h4"/>',
  ({ $, mount, guard, esc, H, download }) => {
    mount(`<form class="panel" id="prepare">
      <label>Kart destesi<textarea id="source" rows="8" maxlength="60000" required>Bir üçgenin kaç köşesi vardır? | 3
Bir saatte kaç dakika vardır? | 60
“Kalem” sözcüğü kaç hecelidir? | 2</textarea></label>
      <p>Her satıra bir soru ve yanıt yazın. İkisini | işaretiyle ayırın. Örneklerin yerine kendi kartlarınızı ekleyebilirsiniz.</p>
      <div class="actions"><button>Karıştır ve başla</button><button class="alt" id="export" type="button">Desteyi indir</button></div></form>
      <section class="panel center" id="study" hidden><div id="face" aria-live="polite"></div>
      <div class="actions"><button id="edit" class="quiet">Desteyi düzenle</button></div></section>`);
    let round, index, review;
    function start(cards) {
      round = H.shuffle(cards);
      index = 0;
      review = [];
      $("prepare").hidden = true;
      $("study").hidden = false;
      draw();
    }
    function draw() {
      if (index === round.length) {
        $("face").innerHTML = `<h2>Tur bitti</h2><p>${index} karttan ${index - review.length} tanesini bildiniz.</p>
          <button id="again">${review.length ? `${review.length} kartı tekrarla` : "Tüm desteyi çalış"}</button>`;
        $("again").onclick = () => start(review.length ? review : H.deck($("source").value));
        $("again").focus();
        return;
      }
      const [question, answer] = round[index];
      $("face").innerHTML = `<p>Kart ${index + 1} / ${round.length}</p><h2>${esc(question)}</h2>
        <button id="flip">Yanıtı göster</button><div hidden id="answer"><p>${esc(answer)}</p>
        <div class="actions"><button id="miss" class="alt">Tekrar et</button><button id="know">Bildim</button></div></div>`;
      $("flip").focus();
      $("flip").onclick = () => {
        $("flip").hidden = true;
        $("answer").hidden = false;
        $("miss").focus();
      };
      $("miss").onclick = () => { review.push(round[index++]); draw(); };
      $("know").onclick = () => { index++; draw(); };
    }
    $("edit").onclick = () => { $("study").hidden = true; $("prepare").hidden = false; $("source").focus(); };
    $("prepare").onsubmit = guard(() => start(H.deck($("source").value)));
    $("export").onclick = () => download("kartlar.txt", $("source").value);
  });
