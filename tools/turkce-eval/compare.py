"""Aynı sorularda iki yanıt kümesini karşılaştırır."""
import argparse
import json
from pathlib import Path

from eval_tr import score


def compare(cases, before, after):
    old, new = score(cases, before), score(cases, after)
    changes = {}
    for key, status in old.items():
        if status != new[key]:
            changes[key] = {"once": status, "sonra": new[key]}
    return {
        "toplam": len(cases),
        "once_dogru": list(old.values()).count("doğru"),
        "sonra_dogru": list(new.values()).count("doğru"),
        "iyilesen": [k for k in changes if new[k] == "doğru"],
        "gerileyen": [k for k in changes if old[k] == "doğru"],
        "eksik": [k for k in new if new[k] == "eksik"],
        "degisimler": changes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cases.json"))
    parser.add_argument("--fail-on-regression", action="store_true")
    args = parser.parse_args()
    try:
        report = compare(*(json.loads(p.read_text(encoding="utf-8"))
                           for p in (args.cases, args.before, args.after)))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if args.fail_on_regression and report["gerileyen"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
