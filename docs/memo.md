# Validation Memo

**To**: Model Risk Management Committee  
**From**: Independent Reviewer (Prakhar Gupta)  
**Subject**: Validation of three PD models on Lending Club data  
**Date**: December 2026

## Model Purpose

Estimate probability of default for 36-month consumer loans at origination for capital, pricing, and adverse-action reasons.

## Conceptual Soundness

- Scorecard: transparent, monotonic bins, regulatory standard. Sound.
- XGBoost: high capacity, black-box interactions. Requires SHAP; less conceptual soundness for pure regulatory use.
- EBM: additive shape functions + limited interactions. Strong conceptual soundness; still approximate when features are collinear.

## Outcomes Analysis

See Validation Results page for AUC, KS, Brier, PSI, etc. on OOT 2015. Numbers are generated from code.

## Findings

| Finding | Rating |
|---------|--------|
| Correlated features make EBM decomposition non-unique | Medium |
| Monotonic constraints cost little discrimination | Low |
| Reason-code disagreement across methods | Medium |
| Approved-only data (no reject inference) | High (limitation) |

## Verdicts

- **Scorecard**: Approve (with standard monitoring).
- **XGBoost**: Approve with conditions (SHAP monitoring, reason-code mapping, challenger role).
- **EBM**: Approve with conditions (document interaction attribution, monitor PSI of shape functions).

All verdicts are subject to the limitations noted below.
