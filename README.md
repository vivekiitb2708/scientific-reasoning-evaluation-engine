# ChemReason | Chemistry LLM Evaluation Benchmark

Independent AI-assisted portfolio prototype for scientific reasoning evaluation. Prepared for Vivek Kumar Verma, IIT Bombay BS Chemistry.

**Status:** 50 draft cases across five domains; 30 numeric checks; zero independently human-reviewed cases. Candidate responses are deliberately constructed examples, not collected LLM outputs. No model leaderboard or measured model accuracy is claimed.

## Demo
Open `docs/index.html` directly in a browser. No API keys or dependencies. The workbench supports filtering, reference reveal, numeric checking, rubric scoring and JSON review export. Dataset is embedded in the HTML for offline use; if editing the JSON, update the embedded array as well.

## Python
Python 3.10+; standard library only.

```sh
python -m unittest discover -s tests -v
python evaluator.py CR-001 -10.2 kJ/mol
```
Numeric checks use 0.5% relative or 0.005 absolute tolerance and exact unit labels. They do not validate derivations or equivalent units. Conceptual cases require human review.

## Methodology
See `METHODOLOGY.md` for rubric, verification and model evaluation protocol. Review every case yourself before claiming expert validation. The 50 cases include parameter variations, not 50 independent reasoning skills.

## Publish
Create a public repository named `chemreason`, upload the contents of this folder (including hidden files), then Settings → Pages → Deploy from a branch → main → /docs → Save. Expected URL: https://vivekiitb2708.github.io/chemreason/ .

## Limitations
No external model runs, independent chemistry review, browser end-to-end test or production safety certification. AI-assisted starter content; do not represent it as paid client work. 