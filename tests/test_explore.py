import unittest
from scripts.explore import sample, coverage

def candidate(ident, operator="O01", dimension="objective", p=.04, **kwargs):
    return dict(id=ident, operator=operator, dimension=dimension, typicality=p,
                mechanism="mechanism " + ident, hard_constraints_pass=True,
                baseline=False) | kwargs

class ExploreTests(unittest.TestCase):
    def test_seed_and_input_order(self):
        rows = [candidate("a"), candidate("b"), candidate("c", "O02")]
        a = sample(rows, [], "seed", count=2)
        b = sample(list(reversed(rows)), [], "seed", count=2)
        self.assertEqual(a["selected"], b["selected"])
        self.assertEqual(len({(r["operator"],r["dimension"]) for r in a["selected"]}), 2)

    def test_underexplored_first(self):
        ledger = [dict(id="old", operator="O01", dimension="objective", status="rejected", reason="test failed")]
        result = sample([candidate("a"), candidate("b","O02")], ledger, "seed", count=1)
        self.assertEqual(result["selected"][0]["id"], "b")

    def test_threshold_baseline_constraints_and_shortfall(self):
        rows = [candidate("a"), candidate("b",p=.1), candidate("c",baseline=True),
                candidate("d",hard_constraints_pass=False)]
        r = sample(rows, [], "seed", count=3)
        self.assertEqual([x["id"] for x in r["selected"]], ["a"])
        self.assertEqual(r["shortfall"], 2)
        self.assertEqual(len(r["excluded"]), 3)
        self.assertEqual(coverage(r["ledger_additions"])["O01/objective"]["selected"], 1)

    def test_duplicate_mechanism_and_id(self):
        for rows in ([candidate("a"), candidate("a")],
                     [candidate("a"), candidate("b",mechanism=" MECHANISM   A ")]):
            with self.assertRaises(ValueError):
                sample(rows, [], "seed")

    def test_invalid_inputs(self):
        for row in [candidate("a",p=float("nan")), candidate("a",p=True),
                    candidate("a",operator="O99"), candidate("a",dimension="unknown")]:
            with self.assertRaises(ValueError):
                sample([row], [], "seed")
        with self.assertRaises(ValueError):
            sample([candidate("a")], [], "")
        with self.assertRaises(ValueError):
            coverage([dict(id="a",operator="O01",dimension="objective",status="promising")])

    def test_reuse_ledger_id_rejected(self):
        r = sample([candidate("a")], [], "seed")
        with self.assertRaises(ValueError):
            sample([candidate("a")], r["ledger_additions"], "seed")

if __name__ == "__main__":
    unittest.main()
