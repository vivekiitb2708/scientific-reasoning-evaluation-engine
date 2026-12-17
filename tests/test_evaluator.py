import unittest,json
from evaluator import evaluate,DATA
class Tests(unittest.TestCase):
 def setUp(self): self.rows=json.loads(DATA.read_text(encoding='utf-8'))
 def test_count(self): self.assertEqual(len({r['id'] for r in self.rows}),50)
 def test_match(self): self.assertEqual(evaluate(self.rows[0],-10.2,'kJ/mol'),'numeric match')
 def test_wrong(self): self.assertEqual(evaluate(self.rows[0],10.2,'kJ/mol'),'numeric mismatch')
 def test_unit(self): self.assertEqual(evaluate(self.rows[0],-10.2,'J/mol'),'unit mismatch')
 def test_concept(self): self.assertEqual(evaluate(self.rows[20],0,''),'human review required')
 def test_all_numeric(self):
  for r in self.rows:
   if r['expected'] is not None: self.assertEqual(evaluate(r,r['expected'],r['unit']),'numeric match')
 def test_nan(self): self.assertEqual(evaluate(self.rows[0],float('nan'),'kJ/mol'),'invalid numeric input')