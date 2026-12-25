# Netron Context 1.0.1

## Windows indir / Download for Windows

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

Run `py desktop.py` from this directory with Python 3.10+ and Tkinter. Run `build-windows.bat` to build an EXE locally. Dark theme, clipboard controls and local processing. Windows binaries and GUI behavior have not yet been verified.

Python 3.10+ ile `py desktop.py` komutunu çalıştırın. EXE oluşturmak için `build-windows.bat` kullanın. Koyu tema ve panoya kopyalama desteği vardır. Windows derlemesi ve arayüz testleri henüz doğrulanmadı.

## 1.2.0 development preview

The desktop export runs in a background worker, displays activity while scanning,
and reports the used character budget on completion. The preview supports
horizontal scrolling, undo and Ctrl+S to save. Unicode text is counted in
characters rather than UTF-8 bytes. Review all generated text before sharing:
secret detection is heuristic, not a guarantee.

These changes are under development on `dev/1.2.0`, not a published release.
