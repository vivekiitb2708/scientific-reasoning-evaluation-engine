"""Scientific provenance and dataset integrity checks."""
import json
import unittest
from collections import Counter
from pathlib import Path
from evaluator import DATA, evaluate

ROOT = Path(__file__).resolve().parents[1]

class DatasetIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(DATA.read_text(encoding="utf-8"))
    def test_count(self):
        self.assertEqual(len(self.rows), 50)
    def test_unique_ids(self):
        self.assertEqual(len({r["id"] for r in self.rows}), 50)
    def test_five_domains(self):
        self.assertEqual(len({r["domain"] for r in self.rows}), 5)
    def test_ten_per_domain(self):
        self.assertEqual(set(Counter(r["domain"] for r in self.rows).values()), {10})
    def test_numeric_count(self):
        self.assertEqual(sum(r["expected"] is not None for r in self.rows), 30)
    def test_provenance(self):
        self.assertTrue(all(r["candidate_source"] == "constructed illustrative response" for r in self.rows))
        self.assertTrue(all(r["review_status"] == "pending human review" for r in self.rows))
    def test_required_fields(self):
        required = {"id","domain","question","reference_answer","candidate_response","error_type","feedback","expected","unit","review_status","candidate_source"}
        for row in self.rows:
            with self.subTest(case=row["id"]):
                self.assertTrue(required.issubset(row))
                self.assertTrue(all(str(row[k]).strip() for k in ("question","reference_answer","candidate_response","error_type","feedback")))
    def test_jsonl_parity(self):
        lines = (ROOT/"docs"/"benchmark.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual([json.loads(x) for x in lines], self.rows)
    def test_oracles(self):
        for row in self.rows:
            if row["expected"] is not None:
                self.assertEqual(evaluate(row,row["expected"],row["unit"]), "numeric match")
            else:
                self.assertEqual(evaluate(row,0,"any"), "human review required")
    def test_website_assets(self):
        for name in ("index.html","styles.css","app.js","favicon.svg","benchmark.json"):
            with self.subTest(name=name):
                self.assertTrue((ROOT/"docs"/name).exists())

if __name__ == "__main__": unittest.main()
