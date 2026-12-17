"""Batch evaluator behavior and invalid-input tests."""
import unittest
from evaluator import load_cases, score, batch_report

class BatchEvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=load_cases()
        cls.num=next(x for x in cls.cases if x["expected"] is not None)
        cls.concept=next(x for x in cls.cases if x["expected"] is None)
    def test_correct_scalar(self):
        self.assertEqual(score(self.num,{"value":self.num["expected"],"unit":self.num["unit"]}),"numeric_match")
    def test_bad_units(self):
        self.assertEqual(score(self.num,{"value":self.num["expected"],"unit":"not-the-unit"}),"wrong_unit")
    def test_nonfinite(self):
        self.assertEqual(score(self.num,{"value":float("nan"),"unit":self.num["unit"]}),"invalid_number")
    def test_boolean(self):
        self.assertEqual(score(self.num,{"value":True,"unit":self.num["unit"]}),"invalid_number")
    def test_conceptual(self):
        self.assertEqual(score(self.concept,{"value":0,"unit":"none"}),"human_review_required")
    def test_missing(self):
        report=batch_report(self.cases,{})
        self.assertEqual(report["overall"]["numerical_cases"],30)
        self.assertEqual(report["overall"]["outcomes"]["missing_response"],30)
        self.assertEqual(report["overall"]["outcomes"]["human_review_required"],20)
    def test_external_response(self):
        report=batch_report(self.cases,{self.num["id"]:{"value":self.num["expected"],"unit":self.num["unit"]}})
        self.assertEqual(report["overall"]["numeric_matches"],1)
    def test_unknown_id(self):
        with self.assertRaisesRegex(ValueError,"Unknown response"):
            batch_report(self.cases,{"NOT_A_CASE":{"value":1,"unit":"mol"}})
    def test_invalid_response_container(self):
        with self.assertRaises(ValueError):
            batch_report(self.cases,[])

if __name__=="__main__":
    unittest.main()
