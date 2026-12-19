Netron.add("iletisim", "Erişilebilirlik", "Sesim Kartları",
  "Konuşmak yerine hazır bir ifadeyi veya kendi mesajınızı büyük yazıyla gösterin.",
  '<path d="M3 5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-9l-6 4v-4H3zM7 8h10M7 13h6"/>',
  ({ $, esc, mount, guard, printButton }) => {
    const phrases = ["Evet", "Hayır", "Teşekkür ederim.", "Bir dakika lütfen.", "Yazarak anlatır mısınız?", "Su istiyorum.",
      "Yardım eder misiniz?", "Biraz sessizlik istiyorum.", "Anlamadım, tekrar eder misiniz?"];
    mount(`<section class="panel"><div class="line"><h2>Hazır ifadeler</h2>${printButton}</div>
      <div id="phrases" class="tiles">${phrases.map(t => `<button class="alt">${esc(t)}</button>`).join("")}</div>
      <form class="fields controls" id="say"><label>Kendi mesajınız<input id="custom" maxlength="160" required autocomplete="off"></label>
      <button>Mesajı göster</button></form></section>
      <dialog id="message" aria-label="İletişim kartı"><div id="big" dir="auto"></div>
      <form method="dialog"><button>Kapat</button></form></dialog>`);
    function show(text) {
      if (!text) throw Error("Bir mesaj yazın.");
      $("big").textContent = text;
      $("big").style.fontSize = text.length > 50 ? "clamp(2rem, 6vw, 5rem)" : "clamp(3rem, 10vw, 9rem)";
      $("message").showModal();
    }
    $("phrases").onclick = e => { if (e.target.matches("button")) show(e.target.textContent); };
    $("say").onsubmit = guard(() => show($("custom").value.trim()));
  });
