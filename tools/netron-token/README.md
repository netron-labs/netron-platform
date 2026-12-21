# Netron Token 1.0.2

Compare two price plans, import CSV or JSON and save a breakdown of cached input, uncached input and output costs.

İki fiyat planını karşılaştırın, CSV veya JSON yükleyin ve önbellek, normal giriş ve çıkış maliyetlerini ayrı ayrı kaydedin.

![Netron Token 1.0.2, Tkinter on Linux](desktop.png)

## 1.0.2 guide / Kullanım

Enable **Compare B** and enter prices per million in the same currency. An empty cache price uses the input price. Zero means free. **Save report** exports JSON. Batch import replaces the counts with totals. Editing counts switches back to manual usage. Batch import does not apply a discount.

**Compare B** ile aynı para biriminde milyon token başına fiyatları girin. Boş önbellek fiyatı giriş fiyatını kullanır. Sıfır ücretsiz demektir. **Save report** JSON kaydeder. Toplu yükleme sayıların yerine toplamları yazar. Sayı düzenlenirse elle girişe dönülür. Otomatik indirim uygulanmaz.

```sh
python token_cost.py 1000000 500000 2 4 --cached-tokens 400000 --cached-rate 1 --compare 1 3 0.5
python token_cost.py 0 0 2 4 --batch usage.csv --details
```

Plan A = 3.6, Plan B = 2.3. Positive `savings_with_B` means B costs less. / Pozitif değer B planının daha ucuz olduğunu gösterir. Bu örnekte fark 1,3.

**usage.csv** (UTF-8)

```csv
input_tokens,output_tokens,cached_tokens
1000000,500000,400000
```

Use integer counts. The optional cached column is part of input. / Tam sayı kullanın. İsteğe bağlı önbellek sütunu giriş sayısına dahildir.

## Windows 1.0.1 / Previous downloads / Önceki sürüm

[Netron Context 1.0.1 (EXE)](https://github.com/netron-labs/netron-platform/releases/download/desktop-1.0.1-f045398/NetronContext.exe) · [Netron Token 1.0.1 (EXE)](https://github.com/netron-labs/netron-platform/releases/download/desktop-1.0.1-f045398/NetronToken.exe)

Windows x64 prerelease. No separate Python installation required. GUI interaction has not been manually verified. [All releases](https://github.com/netron-labs/netron-platform/releases).


Python 3.10+. Offline API cost calculator using actual token counts and user-provided prices per million tokens.

```sh
python token_cost.py 1000000 500000 2 4
python token_cost.py 1000000 0 2 4 --cached-tokens 500000 --cached-rate 1
python -m unittest -v
```

Results: 4 and 1.5 respectively, in the currency of the supplied rates. No live prices or tokenizer included.

## Türkçe

Gerçek token sayılarını ve milyon token başına fiyatları girerek API maliyetini hesaplayın. Önbelleğe alınan giriş tokenları için ayrı fiyat girilebilir. Güncel fiyatları kullanıcı sağlar; araç token saymaz ve ağ bağlantısı kurmaz.

## Batch / Toplu hesaplama

`python token_cost.py 0 0 2 4 --batch usage.json`

JSON array example: `[{"input_tokens":1000,"output_tokens":200}]`. The first two positional counts are ignored in batch mode.

## Windows desktop / Windows masaüstü

Run `py desktop.py` from this directory with Python 3.10+ and Tkinter. Run `build-windows.bat` to build an EXE locally. Dark theme, clipboard controls and local processing. The screenshot shows Tkinter on Linux. Check Releases for Windows builds.

Python 3.10+ ile `py desktop.py` komutunu çalıştırın. EXE oluşturmak için `build-windows.bat` kullanın. Koyu tema ve panoya kopyalama desteği vardır. Ekran görüntüsü Linux üzerinde Tkinter ile alındı. Windows derlemeleri için Releases bölümüne bakın.
