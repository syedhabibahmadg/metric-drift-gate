"""Compare paired experiment metrics against an absolute tolerance."""
import argparse
from decimal import Decimal, DecimalException
import json
from pathlib import Path


def read_metrics(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), parse_float=Decimal,
                      parse_int=Decimal, parse_constant=Decimal)
    if not isinstance(data, dict) or not data or any(
        not isinstance(value, Decimal) or not value.is_finite() for value in data.values()
    ):
        raise ValueError("expected a nonempty object of finite numbers")
    return data


def compare(before, after, tolerance):
    missing = sorted(before.keys() - after.keys())
    deltas = {key: after[key] - before[key] for key in sorted(before.keys() & after.keys())}
    outside = [key for key, delta in deltas.items() if abs(delta) > tolerance]
    return {"missing": missing, "outside_tolerance": outside,
            "deltas": {key: str(delta) for key, delta in deltas.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--tolerance", type=str, default=Decimal(0))
    args = parser.parse_args()
    try:
        tolerance = Decimal(args.tolerance)
        if not tolerance.is_finite() or tolerance < 0:
            raise ValueError("tolerance must be finite and nonnegative")
        report = compare(read_metrics(args.before), read_metrics(args.after), tolerance)
    except (OSError, ValueError, DecimalException, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(bool(report["missing"] or report["outside_tolerance"]))


if __name__ == "__main__":
    raise SystemExit(main())
