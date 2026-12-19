"""Türkçe kısa yanıtlar için çevrimdışı tam eşleşme testi."""
import argparse
import json
import unicodedata
from pathlib import Path


def normalize(text):
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.translate(str.maketrans("Iİ", "ıi")).lower().split())


def score(cases, answers):
    if not isinstance(cases, dict) or not cases:
        raise ValueError("Soru kümesi boş veya geçersiz.")
    if not isinstance(answers, dict) or not all(isinstance(v, str) for v in answers.values()):
        raise ValueError("Yanıtlar bir JSON nesnesi ve değerleri metin olmalı.")
    extra = answers.keys() - cases.keys()
    if extra:
        raise ValueError("Bilinmeyen soru kimliği: " + ", ".join(sorted(extra)))
    result = {}
    for key, case in cases.items():
        options = case.get("accepted") if isinstance(case, dict) else None
        if not isinstance(options, list) or not options or not all(
            isinstance(x, str) and x.strip() for x in options
        ):
            raise ValueError(f"{key} için kabul edilen yanıtları kontrol edin.")
        if key not in answers:
            result[key] = "eksik"
        elif normalize(answers[key]) in map(normalize, options):
            result[key] = "doğru"
        else:
            result[key] = "yanlış"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answers", type=Path)
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cases.json"))
    args = parser.parse_args()
    try:
        data = [json.loads(p.read_text(encoding="utf-8")) for p in (args.cases, args.answers)]
        results = score(*data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for key, status in results.items():
        print(f"{key}: {status}")
    print(f"Doğru: {list(results.values()).count('doğru')}/{len(results)}")
