# Validation Results

All metrics are computed identically for the three models and written to `results/validation.json`.

## Discrimination

- **AUC** (Area Under the ROC Curve): probability that a random defaulter is scored higher than a random non-defaulter.
- **Gini** = 2 × AUC − 1.
- **KS** (Kolmogorov–Smirnov): maximum separation between the cumulative distributions of scores for defaulters and non-defaulters.

Bootstrap 95% confidence intervals are reported, including for the differences between models.

## Calibration

- Decile reliability plot
- **Brier score**: mean squared error of predicted probabilities
- Calibration-in-the-large: mean predicted PD versus observed default rate

## Stability

- **PSI** (Population Stability Index) of the score between train and OOT, 10 bins. Flag at 0.10 (investigate) and 0.25 (material).
- **CSI** (Characteristic Stability Index) for the top 10 features.
- Default rate by vintage.

## Practicality

- Training time
- Scoring latency
- Number of parameters or terms

Thresholds and interpretations are documented next to each metric.
