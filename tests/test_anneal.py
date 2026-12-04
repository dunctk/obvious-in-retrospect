import unittest
from scripts.anneal import validate

def path(**kwargs):
    return dict(id="P1", relaxed=["A1"], representations=["graph","mechanical"],
                mechanism="alternative mechanism",
                checks=[{"id":"A1","status":"restored","reason":"works under original assumption"}],
                outcome="candidate") | kwargs

def cycle(*paths):
    return {"lock":[{"id":"F1","kind":"fact","text":"measured fact"},
                    {"id":"C1","kind":"hard_constraint","text":"fixed constraint"},
                    {"id":"A1","kind":"assumption","text":"revisable assumption"}],
            "paths":list(paths)}

class AnnealTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate(cycle(path()))["outcomes"]["candidate"], 1)

    def test_immutable_and_unknown(self):
        for ident in ["F1","C1","X"]:
            with self.assertRaises(ValueError):
                validate(cycle(path(relaxed=[ident])))

    def test_cooling_required(self):
        with self.assertRaises(ValueError):
            validate(cycle(path(checks=[])))

    def test_conditional_not_candidate(self):
        check = {"id":"A1","status":"conditional","reason":"needs a test"}
        with self.assertRaises(ValueError):
            validate(cycle(path(checks=[check])))
        self.assertEqual(validate(cycle(path(checks=[check],outcome="conditional")))["outcomes"]["conditional"],1)

    def test_replacement_requires_evidence(self):
        check = {"id":"A1","status":"replacement_supported","reason":"new data"}
        with self.assertRaises(ValueError):
            validate(cycle(path(checks=[check])))
        check["evidence"] = ["test:1"]
        self.assertEqual(validate(cycle(path(checks=[check])))["outcomes"]["candidate"],1)

    def test_representations_and_duplicate_ids(self):
        for paths in [(path(representations=["graph"," GRAPH "]),),(path(),path())]:
            with self.assertRaises(ValueError):
                validate(cycle(*paths))

    def test_representation_only(self):
        self.assertEqual(validate(cycle(path(relaxed=[],checks=[])))["paths"],1)

    def test_rejection_propagates(self):
        check = {"id":"A1","status":"rejected","reason":"contradicted"}
        with self.assertRaises(ValueError):
            validate(cycle(path(checks=[check],outcome="conditional")))

if __name__ == "__main__":
    unittest.main()
