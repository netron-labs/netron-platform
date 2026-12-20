# Türkçe Metin Kontrolü

Python 3.10+ ile çevrimdışı metin istatistikleri. Harici bağımlılık yoktur.

```sh
python analiz.py metin.txt
python -m unittest -v
```

Dosya adı verilmezse standart girdiden okur. Çıktı JSON biçimindedir. Türkçe büyük/küçük harf dönüşümü ve Unicode NFC normalizasyonu uygulanır. Sayılar kelime sayılmaz. Araç dilbilgisi veya anlam doğruluğu denetimi yapmaz.
