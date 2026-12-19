// Kullanım için toplum/README.md dosyasına bakın.
const { chromium } = require("playwright");
const { pathToFileURL } = require("node:url");
const { join } = require("node:path");
const assert = require("node:assert/strict");
const { PDFDocument } = require("pdf-lib");
const base = pathToFileURL(process.argv[2] || join(__dirname, "../index.html")).href;

(async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 390, height: 844 }, offline: true });
    page.setDefaultTimeout(4000);
    const errors = [];
    page.on("pageerror", err => errors.push(err.message));
    page.on("request", req => { if (/^https?:/.test(req.url())) errors.push(req.url()); });
    page.on("dialog", d => d.accept());
    const go = async id => {
      await page.goto(base + "#" + id);
      await page.waitForFunction(value => document.querySelector("#workspace h1")?.textContent ===
        document.querySelector('.card[href="#' + value + '"] h2')?.textContent, id);
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), id);
      console.log(id);
    };
    const fill = (id, value) => page.fill(id, value);
    const click = id => page.click(id);
    const expect = async (id, text) => assert.match(await page.innerText(id), text);
    const printPages = async () => (await PDFDocument.load(await page.pdf({ format: "A4" }))).getPageCount();
    await page.goto(base);
    assert.equal(await page.locator(".card").count(), 12);
    await fill("#query", "gonullu");
    assert.equal(await page.locator(".card").count(), 1);
    await fill("#query", "");
    await click("#info");
    await page.keyboard.press("Escape");

    await go("ihtiyac");
    await fill("[name=name]", "Kalem <b>okul</b>");
    await fill("[name=goal]", "3");
    await click("#entry button");
    await click("[data-action=add]");
    await page.reload();
    await expect("#items", /Eksik miktar 2/);
    assert.equal(await page.locator("#items b").count(), 0);
    const [backup] = await Promise.all([page.waitForEvent("download"), click("#save")]);
    await click("[data-action=remove]");
    await expect("#items", /Henüz kayıt yok/);
    await page.setInputFiles("#json", await backup.path());
    await page.locator("#items progress").waitFor();
    await expect("#items", /1 \/ 3/);

    await go("kitap");
    await fill("[name=name]", "Kitap");
    await fill("[name=reader]", "K-1");
    await fill("[name=date]", "2001-02-03");
    await click("#entry button");
    await expect("#summary", /1 gecikmiş/);
    await click("[data-action=return]");
    await expect("#items", /İade edildi/);
    assert.ok(!await page.evaluate(() => localStorage.getItem("netron.toplum.v1.kitap").includes("K-1")));
    await page.setInputFiles("#json", await backup.path());
    await page.locator("#notice", { hasText: "Dosya açılamadı" }).waitFor();
    await expect("#items", /İade edildi/);

    await go("kiler");
    await fill("[name=name]", "Pirinç");
    await fill("[name=date]", "2030-01-15");
    await click("#entry button");
    await click("[data-action=use]");
    await expect("#items", /Tükendi/);
    await click("[data-action=plus]");
    await expect("#summary", /1 paket/);

    await go("okuma");
    await fill("#copy", "Başlangıç\nSon");
    await click("#focus");
    await click("#next");
    await expect("#reading", /^Son$/);
    await page.selectOption("#paper", "dark");
    await fill("#copy", "Yeni metin");
    await expect("#reading", /^Yeni metin$/);

    await go("iletisim");
    await click("#phrases button");
    await expect("#big", /Evet/);
    await page.keyboard.press("Escape");
    await fill("#custom", "İyi günler");
    await click("#say button");
    await expect("#big", /İyi günler/);
    await click("#message button");
    assert.equal(await printPages(), 1);

    await go("renk");
    await fill("#ink", "#ffffff");
    await fill("#bg", "#ffffff");
    await expect("#rating", /AA kaldı/);
    await click("#suggest");
    await expect("#rating", /21 ∶ 1/);
    await fill("#ink", "#ff");
    await expect("#rating", /altı basamak/);

    await go("islem");
    await page.selectOption("#total", "24");
    assert.equal(await page.locator("#questions li").count(), 24);
    assert.equal(await printPages(), 1);
    await click("#key");
    assert.equal(await printPages(), 2);

    await go("gonullu");
    await click("#setup button");
    await page.check('input[value="0-0"]');
    await page.check('input[value="0-1"]');
    await click("#availability button");
    await expect("#list", /Cumartesi sabah — G03 · 1 kişi eksik/);

    await go("kart");
    await fill("#source", "3 + 3 | 6");
    await click("#prepare button");
    await click("#flip");
    await expect("#answer", /6/);
    await click("#miss");
    await click("#again");
    await click("#flip");
    await click("#know");
    await expect("#face", /1 tanesini bildiniz/);

    await go("grup");
    await fill("#roster", "A\nB\nC");
    await click("#group button");
    await expect("#result", /2 kişi/);

    await go("fiyat");
    for (const [i, value] of ["A", "10,5", "500", "B", "19", "1"].entries())
      await page.locator(".package input").nth(i).fill(value);
    await page.locator(".package select").nth(1).selectOption("kg");
    await click("#prices button:not([type])");
    await expect("#order", /1\. B/);
    await expect("#order", /21,00 TL/);
    await page.locator(".package select").nth(1).selectOption("L");
    await click("#prices button:not([type])");
    await expect("#error", /aynı tür/);

    await go("sofra");
    await fill("#ingredients", "1/2 bardak su");
    await click("#recipe button");
    await expect("#scaled", /1,25 bardak su/);
    assert.deepEqual(errors, []);
    console.log("12 araç çevrimdışı çalıştı.");

    // Sunucunun /toplum isteğine yönlendirme yapmadan HTML döndürdüğü durumu taklit et.
    if (!process.argv[2]) {
      const web = await browser.newPage({ offline: true });
      const wrongPaths = [];
      await web.route("**/*", route => {
        const { pathname } = new URL(route.request().url());
        if (pathname === "/toplum") return route.fulfill({ path: join(__dirname, "../index.html") });
        if (!pathname.startsWith("/toplum/")) {
          wrongPaths.push(pathname);
          return route.abort();
        }
        return route.fulfill({ path: join(__dirname, "..", pathname.slice(8)) });
      });
      await web.goto("https://test.invalid/toplum#kitap");
      assert.equal(web.url(), "https://test.invalid/toplum/#kitap");
      assert.equal(await web.locator(".card").count(), 12);
      assert.equal(await web.textContent("#workspace h1", {timeout: 3000}), "Kitap Döngüsü");
      assert.deepEqual(wrongPaths, []);
      console.log("Klasör adresi ve doğrudan bağlantı çalıştı.");
    }
  } finally {
    await browser.close();
  }
})();
