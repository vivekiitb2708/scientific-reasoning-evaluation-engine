"""ChemReason: deterministic scalar checking, not automatic scientific reasoning assessment."""
from __future__ import annotations
import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).parent / "docs" / "benchmark.json"
RTOL = 0.005
ATOL = 0.005

def load_cases(path=DATA):
    cases = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        raise ValueError("Dataset must be a nonempty list")
    if len(set(c["id"] for c in cases)) != len(cases):
        raise ValueError("Duplicate case IDs")
    return cases

def score(case, response):
    """Return an explicit result; conceptual cases must be reviewed by humans."""
    if case.get("expected") is None:
        return "human_review_required"
    if response is None:
        return "missing_response"
    if not isinstance(response, dict):
        return "invalid_response"
    value = response.get("value")
    if type(value) not in (int, float):  # bool is not acceptable
        return "invalid_number"
    try:
        if not math.isfinite(value):
            return "invalid_number"
    except (ValueError, OverflowError):
        return "invalid_number"
    if response.get("unit") != case["unit"]:
        return "wrong_unit"
    expected = case["expected"]
    if type(expected) not in (int, float) or not math.isfinite(expected):
        raise ValueError("Invalid reference oracle for " + case["id"])
    return "numeric_match" if math.isclose(value, expected, rel_tol=RTOL, abs_tol=ATOL) else "numeric_mismatch"

def evaluate(case, value, unit):
    """Backward-compatible check for the original ChemReason interface."""
    result = score(case, {"value": value, "unit": unit.strip()})
    return {
        "human_review_required": "human review required",
        "numeric_match": "numeric match",
        "numeric_mismatch": "numeric mismatch",
        "wrong_unit": "unit mismatch",
        "invalid_number": "invalid numeric input",
    }.get(result, result.replace("_", " "))

def batch_report(cases, responses):
    """Evaluate submitted final numbers only; never infer LLM accuracy from illustrative data."""
    if not isinstance(responses, dict):
        raise ValueError("Responses must be a JSON object keyed by case ID")
    unknown = set(responses) - {c["id"] for c in cases}
    if unknown:
        raise ValueError("Unknown response IDs: " + ", ".join(sorted(unknown)))
    rows = [{"id": c["id"], "domain": c["domain"], "status": score(c, responses.get(c["id"]))} for c in cases]
    def summarize(items):
        counts = Counter(x["status"] for x in items)
        numerical = [x for x in items if x["status"] != "human_review_required"]
        return {
            "total_cases": len(items),
            "numerical_cases": len(numerical),
            "numeric_matches": counts["numeric_match"],
            "numeric_match_rate": counts["numeric_match"] / len(numerical) if numerical else None,
            "outcomes": dict(sorted(counts.items())),
        }
    groups = defaultdict(list)
    for row in rows:
        groups[row["domain"]].append(row)
    return {
        "report_type": "deterministic_numeric_check",
        "provenance": "external_or_illustrative_responses_not_independently_verified",
        "limitations": "This evaluates final numbers and exact unit labels, not scientific reasoning or model capability.",
        "overall": summarize(rows),
        "by_domain": {d: summarize(items) for d, items in sorted(groups.items())},
        "cases": rows,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", nargs="?")
    parser.add_argument("value", nargs="?", type=float)
    parser.add_argument("unit", nargs="?")
    parser.add_argument("--responses", type=Path, help="JSON object keyed by benchmark case IDs")
    parser.add_argument("--output", type=Path, help="Save a JSON report")
    args = parser.parse_args()
    cases = load_cases()
    if args.responses is not None:
        data = json.loads(args.responses.read_text(encoding="utf-8"))
        result = json.dumps(batch_report(cases, data), indent=2, ensure_ascii=False) + "\n"
        if args.output is not None:
            args.output.write_text(result, encoding="utf-8")
            print("Report written to " + str(args.output))
        else:
            print(result, end="")
        return
    if args.id is None or args.value is None or args.unit is None:
        parser.error("Provide ID VALUE UNIT or --responses PATH")
    by_id = {r["id"]: r for r in cases}
    if args.id not in by_id:
        parser.error("unknown case ID")
    print(evaluate(by_id[args.id], args.value, args.unit))

if __name__ == "__main__":
    main()
