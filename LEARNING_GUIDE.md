# ChemReason — Learning & Interview Guide

This guide explains how to demonstrate real understanding of ChemReason instead of merely presenting a polished GitHub page. Work through the exercises yourself; this guide is not evidence that they are complete.

## Walkthrough: CR-001 (thermodynamics)

Given ΔH° = −40 kJ/mol, ΔS° = −100 J/(mol·K), T = 298 K:

Convert entropy to −0.100 kJ/(mol·K). Then ΔG° = ΔH° − TΔS° = −40 − 298(−0.100) = **−10.2 kJ/mol**.

The deliberately wrong response fails because it does not consistently convert J to kJ. Explain why a negative ΔG° concerns standard-state thermodynamic favorability, not necessarily reaction speed.

## Understand the code

1. The public JSON stores tasks, proposed answers, constructed candidate responses, error labels and review status.
2. The website loads it via fetch and derives case counts and category charts from the data.
3. The numeric checker tests a scalar and an exact unit label against a public oracle.
4. The conceptual answers are left to human review.
5. The five-dimension rubric produces draft JSON annotations.
6. The Python unit tests verify implementation behavior, not scientific truth.

## Chemistry questions to practice

- Why must entropy be converted to consistent units before Gibbs energy calculations?
- Under what assumptions does the standard Gibbs expression apply?
- How do concentration and stoichiometric ratios combine in a strong acid–base titration?
- Why can a correct final number still arise from a flawed derivation?
- How is the formal d-electron count related to oxidation state?
- Why does amide nitrogen exhibit weaker basicity than typical amines?
- How do you evaluate an AI answer that proposes an unsafe laboratory operation?
- How should you record uncertainty when a question is underspecified?
- How should two reviewers resolve disagreement on scientific reasoning quality?
- Why is a publicly available reference dataset not a suitable hidden test set?

## Five exercises before discussing this project with OpenTrain

1. Independently verify ten sample reference answers and save your working.
2. Write five genuinely original, difficult chemistry tasks rather than parameter variants.
3. Identify one scientifically ambiguous case and propose a corrected rubric.
4. Compare two externally collected real AI answers under a documented protocol, keeping model/version/date/settings.
5. Write a short explanation of the limitations of numeric-only verification.

## Accurate portfolio description

I developed an AI-assisted chemistry evaluation workbench that makes scientific error identification, scalar verification and human rubric annotation inspectable. The current dataset contains constructed examples, with independent domain expert review still pending. It is not a real-model accuracy study.
