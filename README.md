# Glass Box vs Black Box: An MRM-Style Validation of Credit Default Models

**Built by [Prakhar Gupta](https://prakharquant.github.io)**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prakhar-gupta-5b7250372) [![Twitter](https://img.shields.io/badge/Twitter-1DA1F2?style=for-the-badge&logo=twitter&logoColor=white)](https://x.com/PrakharQuant) [![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:bestofprakhar@gmail.com)

## TL;DR

We compare three Probability-of-Default models on Lending Club data (2007–2015, 36-month loans):
1. **WoE Logistic Scorecard** (regulatory baseline)
2. **XGBoost + SHAP**
3. **Explainable Boosting Machine (EBM)**

Validated the way a bank Model Risk Management (MRM) team would. Key finding: EBMs deliver exact transparency of the *model*, but correlated features make the decomposition non-unique. Guardrails cost little accuracy.

**Site:** [https://prakharquant.github.io/glass-box-vs-black-box-credit-pd/](https://prakharquant.github.io/glass-box-vs-black-box-credit-pd/)

## How to Run (no large download needed)

```bash
git clone https://github.com/PrakharQuant/glass-box-vs-black-box-credit-pd.git
cd glass-box-vs-black-box-credit-pd
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
make data          # generates a small sample if the full 1.3 GB file is missing
make all           # train, validate, experiments, site
```

The sample is enough to exercise the full pipeline. For production-style numbers, download the full dataset from Kaggle and point `raw_path` in `config.yaml` to it.

## Structure

- `src/`: data, features, models, validation, experiments, reporting
- `tests/`: unit tests for leakage, splits, PSI/KS, scorecard scaling
- `docs/`: MkDocs source for the GitHub Pages site
- `results/`, `figures/`: generated artifacts (not raw data)

## License

MIT
