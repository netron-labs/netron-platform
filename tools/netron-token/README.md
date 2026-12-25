# Netron Token 1.0.1

## Windows indir / Download for Windows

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

Run `py desktop.py` from this directory with Python 3.10+ and Tkinter. Run `build-windows.bat` to build an EXE locally. Dark theme, clipboard controls and local processing. Windows binaries and GUI behavior have not yet been verified.

Python 3.10+ ile `py desktop.py` komutunu çalıştırın. EXE oluşturmak için `build-windows.bat` kullanın. Koyu tema ve panoya kopyalama desteği vardır. Windows derlemesi ve arayüz testleri henüz doğrulanmadı.

## 1.2.0 development preview

Compare model costs using your own rates per million tokens, in the same currency.
Create a file named `prices.json`:

```json
{
  "Model A": {"input_rate": 2, "output_rate": 4, "cached_rate": 1},
  "Model B": {"input_rate": 3, "output_rate": 5}
}
```

```sh
python token_cost.py 1000000 500000 --cached-tokens 200000 --compare prices.json
```

The desktop **Compare models** button accepts the same file. Prices are examples,
not live provider prices. This feature is under development on `dev/1.2.0`.
