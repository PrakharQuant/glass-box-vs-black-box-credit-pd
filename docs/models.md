# The Three Models

All models use the same features and the same splits.

## 1. WoE Logistic Scorecard (Regulatory Baseline)

**Analogy**: a points table you can look up by hand.

Optimal binning with `optbinning` (monotonic Weight of Evidence where appropriate), IV-based feature selection, then logistic regression.

Points scaling: base score 600 at 50:1 odds, PDO 20.

Full scorecard table is output to `results/scorecard_table.csv`.

## 2. XGBoost + SHAP

**Analogy**: a committee of deep trees that mix features together.

Early stopping on the validation set. Light tuning (at most 30 Optuna trials). Explanations via TreeExplainer SHAP values.

## 3. Explainable Boosting Machine (EBM)

**Analogy**: one dial per feature plus a few paired dials, summed into log-odds.

From `interpret.glassbox.ExplainableBoostingClassifier` with pairwise interactions.

The GA²M formula:

$$\operatorname{logit}(\mathrm{PD}) = \beta_0 + \sum_i f_i(x_i) + \sum_{i<j} f_{ij}(x_i, x_j)$$

Global term importances, every shape function, and every 2D interaction heatmap are saved.

Training time is logged for every model.
