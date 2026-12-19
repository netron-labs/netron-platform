# Türkçe kısa yanıt değerlendirmesi

Bir modelin kısa yanıtlarını kabul edilen cevaplarla karşılaştırın. Altı örnek soru Türkçe yazım, bilgi, işlem ve sıralama gibi konuları denemenizi sağlar. Bu küçük set genel model kalitesini ölçmek için yeterli değildir.

## Hızlı başlangıç

Python 3.10 veya üstüyle bu klasörde çalıştırın. Harici paket veya API anahtarı gerekmez.

```sh
python eval_tr.py example.json
python -m unittest
```

Örnek sonuç **4/6**. Örnekte sıralama sorusu yanlış, saat sorusu eksik bırakıldı. İkisi de toplam soru sayısına dahildir.

## Kendi modelinizi deneyin

1. [Soru dosyasındaki](cases.json) her kaydın yalnızca `prompt` metnini modele verin.
2. [Örnekteki](example.json) gibi soru kimliklerini anahtar, yanıtları metin olarak UTF-8 JSON dosyasına kaydedin.
3. `python eval_tr.py yanitlar.json` komutunu çalıştırın. Özel soru dosyası için `--cases sorular.json` ekleyin.

Karşılaştırma Türkçe büyük ve küçük harfleri, Unicode NFC biçimini ve fazla boşlukları normalleştirir. Noktalama korunur. Alternatif doğru yanıtları `accepted` listesine ekleyin. Bilinmeyen soru kimlikleri hata verir.

## Sürüm karşılaştırması

[İki yanıt dosyasını karşılaştırın](KARSILASTIRMA.md) ve toplam puan yükselse bile hangi sorularda gerileme olduğunu görün.
