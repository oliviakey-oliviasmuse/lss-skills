"""Six Sigma check-in. This script is the only calculator."""

import argparse
import json
import sys
from statistics import NormalDist

NORMAL = NormalDist()


def sigma_level(defects, opportunities):
    return NORMAL.inv_cdf(1 - (defects / opportunities)) + 1.5


def self_test_payload():
    exact = sigma_level(3.4, 1_000_000)
    unshifted = exact - 1.5
    passed = abs(exact - 6.0) < 0.001 and abs(unshifted - 4.5) < 0.001
    return {
        "sigma": 6.0 if passed else exact,
        "dpmo": 3.4,
        "unshifted_sigma": 4.5 if passed else unshifted,
        "pushed_forward": passed,
        "reasons": [] if passed else ["self-test failed"],
    }


def stop(reasons):
    return {
        "yield_percent": None,
        "dpmo": None,
        "sigma": None,
        "pushed_forward": False,
        "reasons": reasons,
    }


def check(units, opportunities_per_unit, defects, span_days, source, start, end):
    reasons = []
    if span_days < 7:
        reasons.append("span shorter than seven days")
    if not str(source).strip():
        reasons.append("record has no source")
    if not start or not end:
        reasons.append("record has no start or end")
    if opportunities_per_unit < 1:
        reasons.append("opportunities per unit were not set")
    opportunities = units * opportunities_per_unit
    if units < 1 or defects < 0 or defects >= opportunities:
        reasons.append("counts do not match the definitions")
        return stop(reasons)
    if defects == 0:
        reasons.append("no defects in the span")
        return stop(reasons)
    if reasons:
        return stop(reasons)
    dpmo = defects / opportunities * 1_000_000
    level = sigma_level(defects, opportunities)
    yield_percent = (opportunities - defects) / opportunities * 100
    # 3.4 DPMO is 5.99985 on this scale. That passes. 5.99 does not.
    pushed = dpmo <= 3.4 and level >= 5.999
    if not pushed:
        reasons.append("below 6.0 sigma or above 3.4 DPMO")
    return {
        "yield_percent": yield_percent,
        "dpmo": dpmo,
        "sigma": level,
        "pushed_forward": pushed,
        "reasons": reasons,
    }


def emit(payload, code):
    json.dump(payload, sys.stdout)
    sys.stdout.write("\n")
    return code


def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--units", type=int)
    parser.add_argument("--opportunities-per-unit", type=int)
    parser.add_argument("--defects", type=int)
    parser.add_argument("--span-days", type=int)
    parser.add_argument("--source")
    parser.add_argument("--start")
    parser.add_argument("--end")
    args = parser.parse_args(argv)
    fixture = self_test_payload()
    if args.self_test:
        return emit(fixture, 0 if fixture["pushed_forward"] else 2)
    if not fixture["pushed_forward"]:
        return emit(fixture, 2)
    payload = check(
        args.units,
        args.opportunities_per_unit,
        args.defects,
        args.span_days,
        args.source or "",
        args.start or "",
        args.end or "",
    )
    return emit(payload, 0 if payload["pushed_forward"] else 1)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
