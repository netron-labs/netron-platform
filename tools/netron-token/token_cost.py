"""Calculate offline costs from measured usage and rates per million tokens."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import NamedTuple

__version__ = "1.0.2"


class Usage(NamedTuple):
    inputs: int
    outputs: int
    cached: int = 0


class Charges(NamedTuple):
    uncached: Decimal
    cached: Decimal
    output: Decimal

    @property
    def total(self):
        return sum(self)

    def report(self):
        return {k: format(v, "f") for k, v in dict(self._asdict(), total=self.total).items()}


def validate(usage):
    if any(type(n) is not int or n < 0 for n in usage) or usage.cached > usage.inputs:
        raise ValueError("Use non-negative integers. Cached tokens cannot exceed input.")
    return usage


def breakdown(usage, input_rate, output_rate, cached_rate=None):
    i, o, c = validate(usage)
    rates = (input_rate, output_rate, input_rate if cached_rate is None else cached_rate)
    try:
        ir, out, cr = (Decimal(str(x)) for x in rates)
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValueError("Invalid rates") from exc
    if any(not n.is_finite() or n < 0 or abs(n.adjusted()) > 100 for n in (ir, out, cr)):
        raise ValueError("Enter finite non-negative rates in a practical range")
    return Charges((i-c)*ir/1000000, c*cr/1000000, o*out/1000000)


def cost(input_tokens, output_tokens, input_rate, output_rate, cached_tokens=0, cached_rate=None):
    return breakdown(Usage(input_tokens, output_tokens, cached_tokens),
                     input_rate, output_rate, cached_rate).total


def aggregate(records, csv_mode=False):
    i = o = c = count = 0
    for count, row in enumerate(records, 1):
        try:
            if not isinstance(row, dict) or None in row:
                raise ValueError("Expected an object with named columns")
            raw = Usage(row["input_tokens"], row["output_tokens"], row.get("cached_tokens", 0))
            if csv_mode:
                raw = Usage(*(int(n) for n in raw))
            a, b, cached = validate(raw)
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"Record {count}: {exc}") from exc
        i += a
        o += b
        c += cached
    return Usage(i, o, c), count


def load_usage(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        if Path(path).suffix.lower() == ".csv":
            reader = csv.DictReader(f, strict=True)
            headers = reader.fieldnames or []
            if len(headers) != len(set(headers)) or not {"input_tokens", "output_tokens"} <= set(headers):
                raise ValueError("CSV requires unique input_tokens and output_tokens columns")
            return aggregate(reader, True)
        rows = json.load(f)
        if not isinstance(rows, list):
            raise ValueError("Expected a JSON array")
        return aggregate(rows)


def batch_cost(records, input_rate, output_rate, cached_rate=None):
    return breakdown(aggregate(records)[0], input_rate, output_rate, cached_rate).total


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--batch", help="JSON array or CSV with usage columns")
    p.add_argument("input_tokens", type=int)
    p.add_argument("output_tokens", type=int)
    p.add_argument("input_rate")
    p.add_argument("output_rate")
    p.add_argument("--cached-tokens", type=int, default=0)
    p.add_argument("--cached-rate")
    p.add_argument("--details", action="store_true", help="Print JSON cost breakdown")
    p.add_argument("--compare", nargs=3, metavar=("INPUT", "OUTPUT", "CACHED"))
    a = p.parse_args()
    try:
        usage, count = (load_usage(a.batch) if a.batch else
                        (Usage(a.input_tokens, a.output_tokens, a.cached_tokens), 1))
        plan = breakdown(usage, a.input_rate, a.output_rate, a.cached_rate)
        if not (a.details or a.compare):
            print(plan.total)
            return
        report = dict(records=count, usage=usage._asdict(), A=plan.report())
        if a.compare:
            other = breakdown(usage, *a.compare)
            report.update(B=other.report(), savings_with_B=format(plan.total - other.total, "f"))
        print(json.dumps(report, indent=2))
    except (ValueError, OSError, csv.Error) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
