![ChemReason — Scientific AI Evaluation](docs/cover.svg)

# ✳ ChemReason — Scientific AI Evaluation Workbench

**Audit the answer. Examine the reasoning.**

[![Python & JS checks](https://github.com/vivekiitb2708/chemreason/actions/workflows/tests.yml/badge.svg)](https://github.com/vivekiitb2708/chemreason/actions/workflows/tests.yml)
[![Live Demo](https://img.shields.io/badge/LIVE_DEMO-Open_Workbench-16A18E?style=for-the-badge)](https://vivekiitb2708.github.io/chemreason/)

**50 draft cases · 5 chemistry domains · 30 numerical checks · 20 conceptual cases**

An open, AI-assisted portfolio prototype for chemistry reasoning evaluation. Explore constructed candidate answers, discover scientific errors, verify final numeric values, and export draft human evaluation rubrics.

**[Launch the interactive dashboard](https://vivekiitb2708.github.io/chemreason/)**

Vivek Kumar Verma · IIT Bombay · BS Chemistry

---

## 01 / Interactive scientific evaluation dashboard

| Component | Capability |
|---|---|
| Responsive research-inspired website | Animated orbital illustration, premium typography, mobile layout |
| Data-driven analytics | Actual case distribution and constructed error-type categories |
| Searchable question library | Search by ID, topic, domain, task type and error |
| Candidate-response inspection | Read deliberately constructed illustrative answers |
| Reference reveal | Inspect proposed solution, error category and feedback |
| Deterministic numerical checker | Compare scalar answer and exact unit label |
| Human rubric | Score five dimensions and export a draft JSON assessment |
| Open science files | JSON, JSONL, Python evaluation, GitHub Actions |

**Research integrity:** The candidate answers are deliberately constructed illustrations, not responses collected from any named AI model. Every reference answer is still pending independent human review. The website does not claim model accuracy, real-world reliability, expert certification or measured error rates.

## 02 / Scientific coverage

| Chemistry domain | Draft cases | Focus |
|---|---:|---|
| Physical chemistry | 10 | Gibbs energy, thermodynamics and units |
| Analytical chemistry | 10 | Quantitative titration and stoichiometry |
| Organic chemistry | 10 | Resonance, mechanisms and stereochemistry |
| Inorganic chemistry | 10 | Electron counting, coordination and bonding |
| Experimental methods & safety | 10 | Measurement, experimental design and safe practice |
| **Total** | **50** | **30 numerical + 20 conceptual** |

The corpus includes parameter variations. These are not 50 independently authored reasoning skills.

## 03 / Architecture and project files

A public draft chemistry dataset powers the browser workbench. Visitors inspect a response, reveal the reference and annotate its quality. Numerical cases can use deterministic scalar checking; conceptual questions require human assessment. Draft reviews can be exported as JSON.

Project structure:

- **docs/index.html** — accessible workbench and website sections.
- **docs/styles.css** — responsive design system and orbital animations.
- **docs/app.js** — search, filters, charts, numeric check and annotation export.
- **docs/favicon.svg** — custom scientific visual identity.
- **docs/benchmark.json** — 50 draft chemistry evaluation cases.
- **docs/benchmark.jsonl** — equivalent machine-readable JSONL dataset.
- **docs/test.js** — browser logic tests.
- **evaluator.py** — standard-library Python scalar checker and CLI.
- **tests/** — Python automated validation and integrity tests.
- **.github/workflows/tests.yml** — CI pipeline.
- **METHODOLOGY.md** — scoring rules, review procedure and limits.
- **LEARNING_GUIDE.md** — explanations, exercises and interview walkthrough.
- **SCIENTIFIC_LIMITATIONS.md** — current evidence boundary and validation plan.

## 04 / Run locally

Python 3.10+ is sufficient for the site and backend; Node.js 22+ is useful for frontend tests.

First clone: git clone https://github.com/vivekiitb2708/chemreason.git

From the cloned repository run: **python -m http.server 8000 --bind 127.0.0.1 --directory docs**

Then open **http://127.0.0.1:8000/**. The site loads benchmark.json over HTTP; opening the HTML file directly may prevent dataset fetching.

### Check an answer

Run: **python evaluator.py CR-001 -10.2 kJ/mol**

Expected output: **numeric match**

The checker compares final scalar values using 0.5% relative or 0.005 absolute tolerance and an exact unit label. Equivalent units are not automatically converted. A numeric match does **not** show that the reasoning, assumptions or chemical methodology were correct.

### Run tests

- python -m unittest discover -s tests -v
- node docs/test.js
- node --check docs/app.js

Passing software tests do not independently validate the chemistry reference solutions.

## 05 / Human evaluation rubric

Score five separate dimensions: **scientific accuracy, logical reasoning, calculation accuracy, clarity, and completeness**. Ratings are 0, 1, 2 or N/A. The workbench exports provisional human annotations, not certified evaluation labels.

## 06 / Current limitations

| Evidence claim | Current status |
|---|---|
| Public illustrative questions and errors | Available |
| Interactive chemistry workbench | Implemented |
| Deterministic scalar numeric verification | Implemented |
| Expert validation of the full dataset | Pending |
| Genuine model outputs | Not collected |
| Independent model performance metrics | Not measured |
| Held-out scientific evaluation benchmark | Not established |
| Production chemical safety certification | Not provided |

For a credible research-grade next stage, create independently authored difficult tasks, add external source-backed verification, establish two-reviewer labeling with adjudication, collect real model responses with version/date/sampling settings, and evaluate held-out problems.

See [Methodology](METHODOLOGY.md), [Scientific Limitations](SCIENTIFIC_LIMITATIONS.md), and [Learning Guide](LEARNING_GUIDE.md).

## 07 / About

**Vivek Kumar Verma** · IIT Bombay, BS Chemistry

[GitHub profile](https://github.com/vivekiitb2708) · [Portfolio](https://vivekiitb2708.github.io)

This is an **AI-assisted educational portfolio prototype**, not evidence of paid client work or independently published scientific research. Provenance and validation status are deliberately disclosed.
