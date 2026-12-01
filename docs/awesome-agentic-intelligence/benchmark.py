#!/usr/bin/env python3
"""Score normalized capability outputs against a versioned acceptance fixture."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read_json(path):
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def score(fixture, output):
    mandatory = fixture["mandatory"]
    expected = mandatory | fixture.get("optional", {})
    present = {key for key, value in expected.items() if key in output
               and (output[key] is not None or value is None)}
    matched = [key for key, value in expected.items()
               if key in present and type(output[key]) is type(value)
               and output[key] == value]
    return {
        "accepted": all(key in matched for key in mandatory),
        "matched": len(matched),
        "expected": len(expected),
        "covered": len(present),
        "missing_or_wrong": sorted(set(expected) - set(matched)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", help="Fixture ID for an external normalized output")
    parser.add_argument("--output", type=Path, help="JSON object to score")
    args = parser.parse_args()
    fixtures = read_json(ROOT / "fixtures.json")["fixtures"]
    if bool(args.case) != bool(args.output):
        parser.error("--case and --output must be used together")
    if args.case:
        fixture = next((case for case in fixtures if case["id"] == args.case), None)
        if fixture is None:
            parser.error(f"unknown fixture ID {args.case!r}")
        output = read_json(args.output)
        if not isinstance(output, dict):
            parser.error("--output must contain a JSON object")
        result = score(fixture, output)
        print(json.dumps(result, indent=2))
        return 0 if result["accepted"] else 1

    results = []
    for fixture in fixtures:
        reference = score(fixture, fixture["positive_control"])
        negative = score(fixture, fixture["negative_control"])
        results.append({"id": fixture["id"], "positive_control": reference,
                        "negative_control": negative})
    print(json.dumps(results, indent=2))
    return 0 if all(row["positive_control"]["accepted"]
                    and not row["negative_control"]["accepted"] for row in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
