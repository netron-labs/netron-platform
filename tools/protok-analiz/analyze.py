"""UTF-8 metinlerde tokenizasyon öncesi sözcük sıklığı analizi."""
import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path


def analyze(lines, limit=10):
    counts = Counter()
    for line in lines:
        text = unicodedata.normalize("NFC", line).replace("’", "'")
        text = text.translate(str.maketrans("Iİ", "ıi")).lower()
        counts.update(re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", text))
    return {"toplam": counts.total(), "benzersiz": len(counts),
            "tek_gecen": sum(n == 1 for n in counts.values()),
            "sik_sozcukler": dict(counts.most_common(limit))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top pozitif olmalı.")
    try:
        with args.file.open(encoding="utf-8") as source:
            print(json.dumps(analyze(source, args.top), ensure_ascii=False, indent=2))
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
