# Netron Labs · Toplum projeleri

**[12 aracı tarayıcıda aç](https://netron-platform.vercel.app/toplum/)** · [Çevrimdışı kullanım için depoyu indir](https://github.com/netron-labs/netron-platform/archive/refs/heads/main.zip)

Bir öğretmen çalışma kâğıdı hazırlayabilir, bir gönüllü ekibi vardiya planlayabilir, bir okur metnin görünümünü kendine göre ayarlayabilir. Tüm araçlar Türkçe ve ücretsizdir. Kullanmak için hesap, API anahtarı veya sunucu gerekmez.

![Netron Labs araç kataloğu, kategori filtreleri ve arama alanı](katalog.png)

## Araçlar

| Alan | Uygulama | Ne yapabilirsiniz? | Kaynak |
| --- | --- | --- | --- |
| Dayanışma | [İhtiyaç Panosu](https://netron-platform.vercel.app/toplum/#ihtiyac) | Hedef ve toplanan miktarı girin, eksikleri yazdırın. | [ihtiyac.js](projeler/ihtiyac.js) |
| Dayanışma | [Gönüllü Çizelgesi](https://netron-platform.vercel.app/toplum/#gonullu) | Uygun olmayan vardiyaları işaretleyin, görev listesini indirin. | [gonullu.js](projeler/gonullu.js) |
| Dayanışma | [Kitap Döngüsü](https://netron-platform.vercel.app/toplum/#kitap) | Kitapları okur koduyla izleyin, iadeleri kaydedin. | [kitap.js](projeler/kitap.js) |
| Erişilebilirlik | [Rahat Oku](https://netron-platform.vercel.app/toplum/#okuma) | Metnin boyutunu, satır aralığını ve zeminini değiştirin. | [okuma.js](projeler/okuma.js) |
| Erişilebilirlik | [Sesim Kartları](https://netron-platform.vercel.app/toplum/#iletisim) | Bir mesajı büyük yazıyla gösterin veya hazır kartları yazdırın. | [iletisim.js](projeler/iletisim.js) |
| Erişilebilirlik | [Renk Kontrastı](https://netron-platform.vercel.app/toplum/#renk) | İki düz rengin kontrastını ölçün, yazı için siyah veya beyazı deneyin. | [renk.js](projeler/renk.js) |
| Eğitim | [İşlem Atölyesi](https://netron-platform.vercel.app/toplum/#islem) | 12, 18 veya 24 soruluk çalışma kâğıdı ve cevap anahtarı üretin. | [islem.js](projeler/islem.js) |
| Eğitim | [Çalışma Kartları](https://netron-platform.vercel.app/toplum/#kart) | Soru ve yanıt çiftlerini girin, zorlandığınız kartları tekrarlayın. | [kart.js](projeler/kart.js) |
| Eğitim | [Grup Kur](https://netron-platform.vercel.app/toplum/#grup) | Katılımcıları eşit veya yakın büyüklükte gruplara ayırın. | [grup.js](projeler/grup.js) |
| Günlük yaşam | [Birim Fiyat](https://netron-platform.vercel.app/toplum/#fiyat) | Paketleri ortak ölçü birimine çevirip fiyata göre sıralayın. | [fiyat.js](projeler/fiyat.js) |
| Günlük yaşam | [Kiler Takibi](https://netron-platform.vercel.app/toplum/#kiler) | Paket sayılarını ve etiket tarihlerini izleyin. | [kiler.js](projeler/kiler.js) |
| Günlük yaşam | [Sofra Ölçeği](https://netron-platform.vercel.app/toplum/#sofra) | Kesirli veya ondalıklı tarifleri kişi sayısına göre ölçekleyin. | [sofra.js](projeler/sofra.js) |

## İnternetsiz kullanın

1. Yukarıdaki ZIP dosyasını indirip klasöre çıkarın.
2. `toplum` klasöründe `index.html` dosyasını güncel bir tarayıcıda açın. Yanındaki dosyaları aynı klasörde bırakın.
3. Arama kutusuna ihtiyacınız olan sözcüğü yazın. Türkçe klavye kullanmıyorsanız `gonullu` gibi aramalar da çalışır.

## Kayıtlarınız

İhtiyaç Panosu, Kitap Döngüsü ve Kiler Takibi bu tarayıcının yerel depolamasını kullanır. Kayıtlar cihazlar veya ekip üyeleri arasında otomatik olarak eşitlenmez. Tarayıcı kayıt izni vermezse araç açık kaldığı sürece çalışmaya devam eder. Diğer araçlar, araçtan ayrıldığınızda girdilerinizi saklamaz.

- **Yedekle** ile bir JSON dosyası indirin. Klasörü taşımadan veya tarayıcı verilerini silmeden önce bunu yapın.
- **Yedek aç** aynı aracın kayıtlarını, onayınızla, dosyadaki listeyle değiştirir. Önce mevcut listenizin bir kopyasını alın.
- Kayıt ve yedekler düz metindir. Okur ve gönüllü adları yerine kod kullanın. Paylaşılan cihazlarda kişisel bilgi girmeyin.

## Yöntem ve sınırlar

Gönüllü Çizelgesi vardiyaları yazdığınız sırayla işler. Her adımda uygun kişiler arasından en az görev alanları seçer. Vardiya adlarından saat çakışması çıkarmaz. Eksik kalan yerleri ve saatleri ekipçe kontrol edin.

Renk Kontrastı sRGB renklerini, [WCAG 2.2 AA](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) ve [AAA](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html) metin eşikleriyle yuvarlamadan karşılaştırır. Tam bir sayfa erişilebilirliği denetimi yapmaz.

## Geliştirme

Her aracın arayüzü `projeler/` dizininde ayrı bir dosyadadır. `hesap.js` hesaplamaları, `ortak.js` kayıt ve çıktı işlevlerini, `katalog.js` gezinme ile aramayı içerir. Tarayıcıda çalışırken ek kütüphane yüklenmez.

Node.js 22 veya daha yeni bir sürümle, `toplum` dizininden birim testlerini çalıştırabilir ve tek dosyalık sürüm oluşturabilirsiniz. Paketleme komutu mevcut bir dosyanın üzerine yazmaz.

```sh
node --test test/hesap.test.cjs
node paketle.mjs netron-toplum.html
```

İsteğe bağlı tarayıcı testleri için aynı dizinde aşağıdaki komutları çalıştırın. Testler ağ kapalıyken 12 aracı, yedekleme ve geri yüklemeyi, hatalı girişleri ve PDF sayfa sayılarını kontrol eder.

```sh
npm install --no-save --package-lock=false playwright@1.66.1 pdf-lib@1.17.1
npx playwright install chromium --only-shell
node test/tarayici.cjs
node test/tarayici.cjs netron-toplum.html
```
