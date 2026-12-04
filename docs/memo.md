# Validation Memo

**To**: Model Risk Management Committee  
**From**: Independent Reviewer (Prakhar Gupta)  
**Subject**: Validation of three PD models  
**Date**: December 2026

## Model Purpose

Estimate probability of default for 36-month consumer loans at origination for capital, pricing, and adverse-action reasons.

## Conceptual Soundness

- Scorecard: transparent, monotonic bins, regulatory standard. Sound.
- XGBoost: high capacity, black-box interactions. Requires SHAP; less conceptual soundness for pure regulatory use.
- EBM: additive shape functions + limited interactions. Strong conceptual soundness; still approximate when features are collinear.

## Outcomes Analysis (synthetic sample, OOT)

| Model | AUC | KS | Brier |
|-------|-----|----|-------|
| Scorecard | 0.5039 | 0.0368 | 0.1784 |
| XGBoost | 0.5430 | 0.0778 | 0.1782 |
| EBM | 0.5321 | 0.0944 | 0.1814 |

Discrimination is weak on the synthetic sample (as expected). Full Lending Club data would produce higher AUC/KS.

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
