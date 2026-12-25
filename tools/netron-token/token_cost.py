"""Netron Token 1.0 — calculate costs from measured token counts."""
import argparse
import json
from decimal import Decimal, InvalidOperation

__version__ = "1.2.0.dev0"

def cost(input_tokens, output_tokens, input_rate, output_rate, cached_tokens=0, cached_rate=None):
    i, o, c = input_tokens, output_tokens, cached_tokens
    if any(type(n) is not int or n < 0 for n in (i,o,c)) or c > i:
        raise ValueError("Invalid token counts")
    try:
        ir, orate, cr = map(lambda x: Decimal(str(x)), (input_rate, output_rate, input_rate if cached_rate is None else cached_rate))
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValueError("Invalid rates") from exc
    if any(not n.is_finite() or n < 0 for n in (ir,orate,cr)):
        raise ValueError("Invalid rates")
    return ((i-c)*ir + c*cr + o*orate)/Decimal(1000000)

def batch_cost(records, input_rate, output_rate, cached_rate=None):
    """Sum usage records with a shared pricing schedule."""
    cost(0, 0, input_rate, output_rate, cached_rate=cached_rate)
    total = Decimal(0)
    for index, row in enumerate(records, 1):
        try:
            if not isinstance(row, dict):
                raise ValueError("Expected an object")
            total += cost(row["input_tokens"], row["output_tokens"], input_rate, output_rate,
                          row.get("cached_tokens", 0), cached_rate)
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid usage record {index}: {exc}") from exc
    return total

def compare_costs(input_tokens, output_tokens, schedules, cached_tokens=0):
    """Compare user-supplied pricing schedules without hardcoded prices."""
    if not isinstance(schedules, dict) or not schedules:
        raise ValueError("Expected a nonempty object of model pricing schedules")
    cost(input_tokens, output_tokens, 0, 0, cached_tokens)
    results = []
    for name, rates in schedules.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Model names must be nonempty strings")
        if not isinstance(rates, dict) or not {"input_rate", "output_rate"} <= rates.keys():
            raise ValueError(f"Invalid pricing schedule: {name}")
        amount = cost(input_tokens, output_tokens, rates["input_rate"],
                      rates["output_rate"], cached_tokens, rates.get("cached_rate"))
        results.append((name, amount))
    return sorted(results, key=lambda item: (item[1], item[0]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version=__version__)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--batch", help="JSON array of usage records")
    modes.add_argument("--compare", help="JSON object of named model pricing schedules")
    p.add_argument("input_tokens", type=int)
    p.add_argument("output_tokens", type=int)
    p.add_argument("input_rate", type=Decimal, nargs="?")
    p.add_argument("output_rate", type=Decimal, nargs="?")
    p.add_argument("--cached-tokens", type=int, default=0)
    p.add_argument("--cached-rate", type=Decimal)
    a = p.parse_args()
    try:
        if a.compare:
            with open(a.compare, encoding="utf-8") as f:
                schedules = json.load(f, parse_float=Decimal)
            if not isinstance(schedules, dict) or not schedules:
                raise ValueError("Expected a nonempty object of model pricing schedules")
            for name, amount in compare_costs(a.input_tokens, a.output_tokens, schedules, a.cached_tokens):
                print(f"{name}\t{amount:f}")
            return
        if a.input_rate is None or a.output_rate is None:
            raise ValueError("Input and output rates are required outside comparison mode")
        if a.batch:
            with open(a.batch, encoding="utf-8") as f:
                records = json.load(f)
            if not isinstance(records, list):
                raise ValueError("Expected a JSON array")
            print(batch_cost(records, a.input_rate, a.output_rate, a.cached_rate))
        else:
            print(cost(a.input_tokens,a.output_tokens,a.input_rate,a.output_rate,a.cached_tokens,a.cached_rate))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()
