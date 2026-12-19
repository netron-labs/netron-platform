# İki model sürümünü karşılaştırma

Yeni sürümün toplam puanı yükselirken eskiden doğru yanıtladığı bir soruyu kaçırıp kaçırmadığını kontrol edin. Çalıştırmak için Python 3.10 veya üstü yeterlidir.

Depo kökünde şu komutları çalıştırın.

```sh
cd tools/turkce-eval
python compare.py example.json candidate.json
```

Örnek veriler elle hazırlandı. İlk dosyada 4, ikinci dosyada 5 doğru yanıt var. İkinci sürüm sıralama ve saat sorularını düzeltirken işlem sorusunda 7 yerine 8 diyor. Bu nedenle raporda `gerileyen` listesinde `islem` görünür.

## Kendi denemeniz

Aynı soru kümesi için iki yanıt dosyası hazırlayın. [Girdi biçimi](README.md) her iki sürüm için de aynıdır. Özel soru kümesini `--cases sorular.json` ile seçebilirsiniz.

```sh
python compare.py once.json sonra.json --fail-on-regression > rapor.json
```

- **0** başarılı karşılaştırma anlamına gelir.
- **1** yalnızca bayrak açıkken, önceden doğru olan bir yanıt yanlış veya eksik olduğunda döner.
- **2** okunamayan dosya, geçersiz girdi veya komut hatası anlamına gelir.

`eksik` listesi ikinci dosyada bulunmayan tüm soru kimliklerini gösterir. `degisimler` yalnızca puanlama durumu değişen soruları listeler. İki farklı yanlış yanıt aynı durumda kalır. Rapor ham yanıtları içermez.
