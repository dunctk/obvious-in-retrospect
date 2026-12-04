#!/usr/bin/env python3
"""Check a cumulative discovery session's budget and research-note lineage."""
import argparse
import json
import sys
from pathlib import Path

KINDS = {"hypothesis", "partial", "failure", "synthesis", "review"}
OUTCOMES = {"untested", "supported", "contradicted", "inconclusive"}
PHASES = {"exploration", "verification"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def nonnegative(x):
    return type(x) is int and x >= 0

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def validate(session):
    require(isinstance(session, dict), "session must be an object")
    budget = session.get("budget")
    require(isinstance(budget, dict), "budget required")
    total, reserve = budget.get("total"), budget.get("verification_reserve")
    require(nonnegative(total) and nonnegative(reserve) and reserve <= total,
            "invalid budget or verification reserve")
    notes = session.get("notes")
    require(isinstance(notes, list), "notes must be a list")
    seen = {}
    used = dict.fromkeys(sorted(PHASES), 0)
    outcomes = dict.fromkeys(sorted(OUTCOMES), 0)
    for n in notes:
        require(isinstance(n, dict), "note must be an object")
        ident = n.get("id")
        require(nonempty(ident) and ident not in seen, "unique note ID required")
        for field in ("path", "claim", "limitation", "next_test"):
            require(nonempty(n.get(field)), f"{ident}: {field} required")
        parents = n.get("parents")
        require(isinstance(parents, list) and all(nonempty(p) and p in seen for p in parents),
                f"{ident}: parents must refer to earlier notes")
        require(len(set(parents)) == len(parents), f"{ident}: duplicate parent")
        kind, outcome, phase = n.get("kind"), n.get("outcome"), n.get("phase")
        require(kind in KINDS and outcome in OUTCOMES and phase in PHASES,
                f"{ident}: invalid kind, outcome or phase")
        evidence = n.get("evidence")
        require(isinstance(evidence, list) and all(nonempty(e) for e in evidence),
                f"{ident}: evidence must be a list of locators")
        require(outcome not in {"supported", "contradicted"} or bool(evidence),
                f"{ident}: claimed result requires evidence locators")
        if kind == "synthesis":
            require(len({seen[p]["path"] for p in parents}) >= 2,
                    f"{ident}: synthesis requires parents from distinct paths")
        if kind == "review":
            require(phase == "verification" and bool(parents),
                    f"{ident}: review must reference earlier notes in verification phase")
        effort = n.get("effort")
        require(nonnegative(effort), f"{ident}: invalid effort")
        used[phase] += effort
        require(used["exploration"] <= total - reserve, "exploration exceeds reserved budget")
        require(sum(used.values()) <= total, "total budget exceeded")
        seen[ident] = n
        outcomes[outcome] += 1
    remaining = total - sum(used.values())
    protected = max(0, reserve - used["verification"])
    return {"notes": len(seen), "paths": sorted({n["path"] for n in notes}),
            "outcomes": outcomes, "effort_used": used, "remaining_total": remaining,
            "remaining_exploration": max(0, min(total-reserve-used["exploration"], remaining-protected)),
            "remaining_verification_reserve": protected,
            "syntheses": [n["id"] for n in notes if n["kind"] == "synthesis"],
            "warning": "Structure and budget checked; evidence and novelty not independently verified."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        data = json.loads(sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8"))
        print(json.dumps(validate(data), indent=2, sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
