# Scientific limitations and validation plan

## Current evidence

ChemReason contains 50 AI-assisted **constructed illustrative cases**, including parameterized variants. These are draft chemistry task examples, not measured AI model errors. All dataset entries remain **pending human review**. The public JSON reference answers are not a hidden evaluation set.

## What the software checks

- A final scalar answer can be compared to the stored reference value using relative tolerance 0.005 and absolute tolerance 0.005.
- The unit label must match exactly. Equivalent units are not converted.
- A numeric match does **not** establish correct chemical reasoning, safe methodology, or scientific truth.
- Conceptual questions require a reviewer. The browser produces draft, non-certified annotations.
- Error-class charts count *constructed labels*, not observed failures of commercial models.

## Threats to validity

1. AI-generated reference material can itself be wrong.
2. Templates with many different numbers are not a diverse set of distinct reasoning skills.
3. All correct answers are published publicly; hidden generalization is not measured.
4. A correct number may be reached by invalid scientific assumptions.
5. User-created rubrics may disagree unless reviewers are trained and calibrated.
6. No real model outputs, version records, sampling protocols or measured model comparisons have been collected.

## How to develop a real benchmark

Write original problems, source-check references, independently recompute numerical answers, involve two qualified reviewers, adjudicate disagreements, establish a hidden test partition, collect genuine model responses with provenance, record version/date/sampling parameters, and report uncertainty together with failure cases.

This project is a portfolio engineering demonstration, not laboratory safety guidance or a validated scientific assessment instrument.
