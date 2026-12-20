"""Offline Turkish text statistics; Python 3.10+, no dependencies."""
import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

def analyze(text: str) -> dict:
    text = unicodedata.normalize("NFC", text)
    normalized = text.translate(str.maketrans({"I": "ı", "İ": "i", "’": "'"})).lower()
    words = re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*", normalized)
    counts = Counter(words)
    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": len(counts),
        "lines": len(text.splitlines()),
        "average_word_length": round(sum(map(len, words)) / len(words), 2) if words else 0,
        "most_common": counts.most_common(10),
    }

def main():
    parser = argparse.ArgumentParser(description="Türkçe metin istatistikleri")
    parser.add_argument("file", nargs="?", help="UTF-8 metin dosyası; verilmezse stdin")
    args = parser.parse_args()
    try:
        source = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Okuma hatası: {exc}\n")
    print(json.dumps(analyze(source), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
