"""Deterministic numeric checks; conceptual answers require human review."""
import argparse,json,math
from pathlib import Path
DATA=Path(__file__).parent/'docs'/'benchmark.json'
def evaluate(case,value,unit):
    if case['expected'] is None: return 'human review required'
    if not math.isfinite(value): return 'invalid numeric input'
    if unit.strip()!=case['unit']: return 'unit mismatch'
    return 'numeric match' if math.isclose(value,case['expected'],rel_tol=0.005,abs_tol=0.005) else 'numeric mismatch'
def main():
    parser=argparse.ArgumentParser(); parser.add_argument('id'); parser.add_argument('value',type=float); parser.add_argument('unit'); a=parser.parse_args()
    cases={r['id']:r for r in json.loads(DATA.read_text(encoding='utf-8'))}
    if a.id not in cases: parser.error('unknown case ID')
    print(evaluate(cases[a.id],a.value,a.unit))
if __name__=='__main__': main()