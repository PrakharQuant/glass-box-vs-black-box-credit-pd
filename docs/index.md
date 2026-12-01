# Glass Box vs Black Box

**An MRM-Style Validation of Credit Default Models**

Built by [Prakhar Gupta](https://prakharquant.github.io)

## TL;DR

Three Probability-of-Default models trained on the same Lending Club 36-month loans (issued through 2015 so every loan had time to mature):

- **WoE Logistic Scorecard** — the regulatory baseline, a points table.
- **XGBoost + SHAP** — a committee of trees with post-hoc explanations.
- **Explainable Boosting Machine (EBM)** — one dial per feature plus a few paired dials, summed into log-odds.

Validated identically with discrimination, calibration, stability, and practicality metrics. Experiments probe whether "exact transparency" survives correlated inputs and risk-officer constraints.

## Headline Results (Out-of-Time 2015)

| Model | AUC | Gini | KS | Brier |
|-------|-----|------|----|-------|
| Scorecard | TBD | TBD | TBD | TBD |
| XGBoost | TBD | TBD | TBD | TBD |
| EBM | TBD | TBD | TBD | TBD |

*All numbers generated from `results/`.*

## 3 Key Findings

1. EBMs explain the model exactly, but with correlated features the decomposition is not unique.
2. Monotonic guardrails cost little discrimination.
3. Reason-code agreement across methods is imperfect; document the attribution choice for interactions.

## Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prakhar-gupta-5b7250372) [![Twitter](https://img.shields.io/badge/Twitter-1DA1F2?style=flat&logo=twitter&logoColor=white)](https://x.com/PrakharQuant) [![Gmail](https://img.shields.io/badge/Gmail-D14836?style=flat&logo=gmail&logoColor=white)](mailto:bestofprakhar@gmail.com)
