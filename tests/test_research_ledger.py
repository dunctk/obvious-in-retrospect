import unittest
from scripts.research_ledger import validate

def note(ident, path="a", **kwargs):
    return dict(id=ident, path=path, parents=[], kind="hypothesis",
                claim="testable claim", evidence=[], limitation="not tested",
                next_test="compare with control", effort=1,
                phase="exploration", outcome="untested") | kwargs

def session(*notes):
    return {"budget":{"total":7,"verification_reserve":2},"notes":list(notes)}

class LedgerTests(unittest.TestCase):
    def test_synthesis_and_review(self):
        r = validate(session(note("a"),note("b","b"),
            note("c","c",kind="synthesis",parents=["a","b"]),
            note("d","review",kind="review",parents=["c"],phase="verification")))
        self.assertEqual(r["remaining_total"],3)
        self.assertEqual(r["remaining_exploration"],2)
        self.assertEqual(r["syntheses"],["c"])

    def test_invalid_lineage(self):
        for rows in [(note("a",parents=["later"]),),
                     (note("a"),note("a")),
                     (note("a"),note("b"),note("c",kind="synthesis",parents=["a","b"]))]:
            with self.assertRaises(ValueError):
                validate(session(*rows))

    def test_reserve_and_total(self):
        with self.assertRaises(ValueError):
            validate(session(note("a",effort=6)))
        with self.assertRaises(ValueError):
            validate(session(note("a",effort=5),note("b",phase="verification",effort=3)))

    def test_evidence_requirement(self):
        with self.assertRaises(ValueError):
            validate(session(note("a",outcome="supported")))
        self.assertEqual(validate(session(note("a",outcome="supported",evidence=["test:1"])))["outcomes"]["supported"],1)

    def test_review_and_effort_constraints(self):
        for n in [note("a",effort=True),note("a",effort=-1),
                  note("a",kind="review",phase="verification")]:
            with self.assertRaises(ValueError):
                validate(session(n))

if __name__ == "__main__":
    unittest.main()
