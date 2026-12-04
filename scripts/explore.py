#!/usr/bin/env python3
"""Reproducible candidate selection and coverage ledger for discovery paths.

Inspired by Creative Multiverse (MIT); see references/exploration.md.
No model calls, scientific scoring, or claims of calibrated probability.
"""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

OPERATORS = tuple(f"O{i:02}" for i in range(1, 12))
DIMENSIONS = ("assumption", "objective", "mechanism", "architecture", "application", "domain")
STATUSES = ("selected", "investigated", "rejected", "promising")

def require(condition, message):
    if not condition:
        raise ValueError(message)

def cell(record):
    op, dim = record.get("operator"), record.get("dimension")
    require(op in OPERATORS and dim in DIMENSIONS, "unknown operator or dimension")
    return op + "/" + dim

def coverage(records):
    require(isinstance(records, list), "ledger must be a list")
    counts = {op + "/" + dim: dict.fromkeys(STATUSES, 0)
              for op in OPERATORS for dim in DIMENSIONS}
    seen = set()
    for r in records:
        require(isinstance(r, dict), "ledger record must be an object")
        k = cell(r)
        ident = r.get("id")
        require(isinstance(ident, str) and bool(ident.strip()) and ident not in seen,
                "ledger IDs must be unique nonempty strings")
        seen.add(ident)
        status = r.get("status")
        require(status in STATUSES, "unknown ledger status")
        if status != "selected":
            require(isinstance(r.get("reason"), str) and bool(r["reason"].strip()),
                    "investigated paths require a reason or evidence locator")
        counts[k][status] += 1
    return counts

def sample(candidates, ledger, seed, threshold=0.1, count=3):
    require(isinstance(seed, str) and bool(seed.strip()), "explicit seed required")
    require(isinstance(threshold, (int, float)) and not isinstance(threshold, bool)
            and math.isfinite(threshold) and 0 < threshold <= 1, "invalid threshold")
    require(isinstance(count, int) and not isinstance(count, bool) and count > 0,
            "count must be a positive integer")
    require(isinstance(candidates, list) and bool(candidates), "nonempty candidates required")
    counts = coverage(ledger)
    seen = {r["id"] for r in ledger}
    mechanisms = set()
    eligible, excluded = [], []
    for c in candidates:
        require(isinstance(c, dict), "candidate must be an object")
        k = cell(c)
        ident, mechanism = c.get("id"), c.get("mechanism")
        require(isinstance(ident, str) and bool(ident.strip()) and ident not in seen,
                "candidate IDs must be unique and not already in ledger")
        seen.add(ident)
        require(isinstance(mechanism, str) and bool(mechanism.strip()), "mechanism required")
        p = c.get("typicality")
        require(isinstance(p, (int, float)) and not isinstance(p, bool)
                and math.isfinite(p) and 0 <= p <= 1, "invalid typicality")
        require(isinstance(c.get("hard_constraints_pass"), bool), "hard constraint flag required")
        require(isinstance(c.get("baseline"), bool), "baseline flag required")
        if not c["hard_constraints_pass"]:
            excluded.append({"id": ident, "reason": "hard constraint failure"})
        elif c["baseline"]:
            excluded.append({"id": ident, "reason": "retain separately as baseline"})
        elif p >= threshold:
            excluded.append({"id": ident, "reason": "outside exploration threshold"})
        else:
            # Exact normalized duplicates only; semantic dedup is an agent responsibility.
            norm = " ".join(mechanism.casefold().split())
            require(norm not in mechanisms, "duplicate eligible mechanism: " + mechanism)
            mechanisms.add(norm)
            eligible.append(c)
    chosen = []
    # Prefer less-visited cells, then reproducible pseudo-random ordering.
    # No ranking by typicality or subjective quality within the eligible set.
    while eligible and len(chosen) < count:
        def priority(c):
            tie = hashlib.sha256(json.dumps([seed, c["id"]]).encode()).hexdigest()
            return sum(counts[cell(c)].values()), tie, c["id"]
        c = min(eligible, key=priority)
        eligible.remove(c)
        chosen.append(c)
        counts[cell(c)]["selected"] += 1
    return {"selected": chosen, "excluded": excluded,
            "unselected_ids": [c["id"] for c in eligible],
            "requested": count, "shortfall": count - len(chosen),
            "seed": seed, "threshold": threshold, "coverage_after_selection": counts,
            "ledger_additions": [{"id": c["id"], "operator": c["operator"],
                                  "dimension": c["dimension"], "status": "selected"}
                                 for c in chosen]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["sample", "coverage"])
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        payload = json.loads(sys.stdin.read() if args.input == "-" else
                             Path(args.input).read_text(encoding="utf-8"))
        require(isinstance(payload, dict), "input must be a JSON object")
        if args.command == "coverage":
            result = coverage(payload["ledger"])
        else:
            result = sample(payload["candidates"], payload.get("ledger", []),
                            payload["seed"], payload.get("threshold", 0.1),
                            payload.get("count", 3))
        print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
