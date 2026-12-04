#!/usr/bin/env python3
"""Validate a cognitive annealing cycle; never certify evidence or truth."""
import argparse
import json
import sys
from pathlib import Path

KINDS = {"fact", "hard_constraint", "assumption", "preference"}
RELAXABLE = {"assumption", "preference"}
CHECKS = {"restored", "replacement_supported", "conditional", "rejected"}
OUTCOMES = {"conditional", "candidate", "rejected"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def rows(obj, key):
    value = obj.get(key)
    require(isinstance(value, list), f"{key} must be a list")
    return value

def validate(cycle):
    require(isinstance(cycle, dict), "cycle must be an object")
    lock = {}
    for item in rows(cycle, "lock"):
        require(isinstance(item, dict), "lock entry must be an object")
        ident, kind = item.get("id"), item.get("kind")
        require(nonempty(ident) and ident not in lock, "unique lock ID required")
        require(kind in KINDS and nonempty(item.get("text")), "invalid lock entry")
        lock[ident] = kind
    require(bool(lock), "lock must not be empty")
    seen = set()
    outcomes = dict.fromkeys(sorted(OUTCOMES), 0)
    for path in rows(cycle, "paths"):
        require(isinstance(path, dict), "path must be an object")
        ident = path.get("id")
        require(nonempty(ident) and ident not in seen, "unique path ID required")
        seen.add(ident)
        relaxed = rows(path, "relaxed")
        require(len(relaxed) <= 1, f"{ident}: relax at most one condition")
        require(all(nonempty(r) and lock.get(r) in RELAXABLE for r in relaxed),
                f"{ident}: unknown or immutable condition")
        reps = rows(path, "representations")
        require(all(nonempty(r) for r in reps) and
                len({r.strip().casefold() for r in reps}) >= 2,
                f"{ident}: two distinct representations required")
        require(nonempty(path.get("mechanism")), f"{ident}: mechanism required")
        checked = {}
        for check in rows(path, "checks"):
            require(isinstance(check, dict), f"{ident}: invalid check")
            cid, status = check.get("id"), check.get("status")
            require(nonempty(cid) and cid in relaxed and cid not in checked,
                    f"{ident}: check must refer to a relaxed condition exactly once")
            require(status in CHECKS and nonempty(check.get("reason")),
                    f"{ident}: invalid check status or reason")
            if status == "replacement_supported":
                evidence = rows(check, "evidence")
                require(bool(evidence) and all(nonempty(e) for e in evidence),
                        f"{ident}: replacement requires evidence locators")
            checked[cid] = status
        require(set(checked) == set(relaxed), f"{ident}: missing restoration check")
        outcome = path.get("outcome")
        require(outcome in OUTCOMES, f"{ident}: invalid outcome")
        require(outcome != "candidate" or
                all(s in {"restored", "replacement_supported"} for s in checked.values()),
                f"{ident}: unresolved or rejected condition cannot pass cooling")
        require("rejected" not in checked.values() or outcome == "rejected",
                f"{ident}: rejected condition requires rejected path")
        outcomes[outcome] += 1
    return {"lock_entries": len(lock), "paths": len(seen), "outcomes": outcomes,
            "warning": "Structure checked only; facts, constraints, evidence and novelty require independent review."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        print(json.dumps(validate(json.loads(raw)), indent=2, sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
