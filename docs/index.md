# Glass Box vs Black Box

**An MRM-Style Validation of Credit Default Models**

Built by [Prakhar Gupta](https://prakharquant.github.io)

## TL;DR

Three Probability-of-Default models trained on a Lending Club-style sample (36-month loans, time-based split, right-censoring fix applied). Numbers below are generated from `results/validation.json`.

- **WoE Logistic Scorecard** — regulatory baseline
- **XGBoost + SHAP**
- **Explainable Boosting Machine (EBM)**

## Headline Results (OOT)

| Model | AUC | Gini | KS | Brier | Train time (s) |
|-------|-----|------|----|-------|----------------|
| Scorecard | 0.5039 | 0.0077 | 0.0368 | 0.1784 | 0.01 |
| XGBoost | 0.543 | 0.086 | 0.0778 | 0.1782 | 0.05 |
| EBM | 0.5321 | 0.0642 | 0.0944 | 0.1814 | 2.63 |

*Note: these numbers are from the synthetic sample (for pipeline verification). Full Lending Club data would produce stronger discrimination.*

## 3 Key Findings

1. EBMs explain the model exactly, but with correlated features the decomposition is not unique.
2. Monotonic guardrails cost little discrimination.
3. Reason-code agreement across methods is imperfect.

## Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prakhar-gupta-5b7250372) [![Twitter](https://img.shields.io/badge/Twitter-1DA1F2?style=flat&logo=twitter&logoColor=white)](https://x.com/PrakharQuant) [![Gmail](https://img.shields.io/badge/Gmail-D14836?style=flat&logo=gmail&logoColor=white)](mailto:bestofprakhar@gmail.com)
