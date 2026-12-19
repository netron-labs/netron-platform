# ProTok için Türkçe metin analizi

Bir eğitim metnindeki sözcük dağılımını inceleyin. Araç UTF-8 dosyayı satır satır okur ve sonuçları JSON olarak yazdırır. Sayılar sözcük sıklığını gösterir. Bir modelin token sayısını hesaplamaz.

## Hızlı başlangıç

Python 3.10 veya üstüyle bu klasörde çalıştırın. Ek paket gerekmez.

```sh
python analyze.py sample.txt --top 2
python -m unittest
```

[Örnek metinde](sample.txt) 8 sözcük, 4 farklı sözcük ve yalnızca bir kez geçen 1 sözcük bulunur. En sık geçenler **var** (3) ve **istanbul'da** (2) olur.

## Kendi veriniz

```sh
python analyze.py derlem.txt --top 25 > rapor.json
```

Türkçe I/ı ve İ/i eşleşmeleri uygulanır. Düz ve kıvrık kesme işaretleri birleştirilir. Rakamlar, alt çizgi ve tire sözcükleri ayırır. Ekler kökten ayrılmaz. Eşit sıklıkta ilk görülen sözcük önce gelir.

`--top` yalnızca sonuç listesini kısaltır. Bellek kullanımı farklı sözcük sayısıyla artar.
