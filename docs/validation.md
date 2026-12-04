# Validation Results

All metrics computed on the OOT set and written to `results/validation.json`.

## Discrimination

| Model | AUC (95% CI) | Gini | KS |
|-------|--------------|------|----|
| Scorecard | 0.5039 (0.4579–0.548) | 0.0077 | 0.0368 |
| XGBoost | 0.5430 (0.5043–0.5839) | 0.0860 | 0.0778 |
| EBM | 0.5321 (0.4888–0.5818) | 0.0642 | 0.0944 |

AUC = probability a random defaulter is scored higher than a random non-defaulter.  
Gini = 2×AUC − 1.  
KS = maximum separation between score distributions.

## Calibration

| Model | Brier | Mean predicted | Observed rate |
|-------|-------|----------------|---------------|
| Scorecard | 0.1784 | 0.2338 | 0.2320 |
| XGBoost | 0.1782 | 0.2521 | 0.2320 |
| EBM | 0.1814 | 0.2930 | 0.2320 |

## Practicality

Training times are shown on the Home page.

*These numbers come from the synthetic sample used for pipeline verification. Full data yields higher discrimination.*
