# Netron Context 1.0.2

Review files beside the Markdown preview, toggle individual paths and track the character limit.

Markdown önizlemesinin yanında dosyaları seçin ve kalan karakter bütçesini takip edin.

![Netron Context 1.0.2, Tkinter on Linux](desktop.png)

## 1.0.2 guide / Kullanım

Choose a folder and press **Generate** or Ctrl+Enter. Double-click a file or press Space to exclude or restore it. **Restore files** clears manual exclusions. A rescan reads the current files on disk. Budget counts Markdown headings and fences too. A file marked **Budget** did not fit. Smaller files may still fit. Protected content is never shown in the preview when detected.

Klasörü seçip **Generate** veya Ctrl+Enter ile tarayın. Çift tık veya boşluk tuşu dosyayı çıkarır ya da geri ekler. **Restore files** elle yapılan seçimleri sıfırlar. Her taramada dosyalar diskten tekrar okunur. Başlık ve kod çitleri de bütçeye dahildir. **Budget** işaretli dosya sığmamıştır. Daha küçük dosyalar yine de eklenebilir.

```sh
python context.py ./project --budget 50000 --report --output context.md 2> report.json
```

The optional report lists paths, included character counts, status and skip counts on stderr. Review paths before sharing. Filtered directories are pruned before counting.

İsteğe bağlı rapor dosya yollarını, eklenen karakter sayılarını, durumları ve atlama sayılarını standart hata akışına yazar. Paylaşmadan önce yolları kontrol edin. Baştan elenen klasörlerin içeriği sayılmaz.

## Windows 1.0.1 / Previous downloads / Önceki sürüm

[Netron Context 1.0.1 (EXE)](https://github.com/netron-labs/netron-platform/releases/download/desktop-1.0.1-f045398/NetronContext.exe) · [Netron Token 1.0.1 (EXE)](https://github.com/netron-labs/netron-platform/releases/download/desktop-1.0.1-f045398/NetronToken.exe)

Windows x64 prerelease. No separate Python installation required. GUI interaction has not been manually verified. [All releases](https://github.com/netron-labs/netron-platform/releases).


Local source-to-Markdown exporter / Yerel kaynak kodu bağlam aktarıcısı.

Python 3.10+, no external dependencies.

```sh
python context.py /path/to/project --budget 100000 > context.md
python -m unittest -v
```

Exports selected source and documentation files with relative paths, within a character budget. Hidden files, common dependency folders and suspicious credential patterns are skipped. No network calls. This is not a complete secret scanner: inspect the output before sharing it with any AI service. The budget is characters, not tokens. GitHub repositories must first be cloned locally.

## Türkçe

Kaynak kodlarını ve dokümantasyonu dosya yollarıyla birlikte Markdown biçimine dönüştürür. Gizli dosyalar, bağımlılık klasörleri ve bazı hassas bilgi kalıpları atlanır. Ağ bağlantısı kullanmaz. Gizli bilgi tespiti kesin değildir; çıktıyı paylaşmadan önce inceleyin. Bütçe token değil karakter sayısıdır. GitHub depolarını önce yerel olarak klonlayın.

## File selection / Dosya seçimi

`python context.py ./project --include '*.py' --exclude 'tests/*' --output context.md`

Output must not already exist. / Çıktı dosyası önceden mevcut olmamalıdır.

## Windows desktop / Windows masaüstü

Run `py desktop.py` from this directory with Python 3.10+ and Tkinter. Run `build-windows.bat` to build an EXE locally. Dark theme, clipboard controls and local processing. The screenshot shows Tkinter on Linux. Check Releases for Windows builds.

Python 3.10+ ile `py desktop.py` komutunu çalıştırın. EXE oluşturmak için `build-windows.bat` kullanın. Koyu tema ve panoya kopyalama desteği vardır. Ekran görüntüsü Linux üzerinde Tkinter ile alındı. Windows derlemeleri için Releases bölümüne bakın.
