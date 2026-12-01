# Limitations & Next Steps

- **Approved-only data**: no reject inference; the population is already filtered by Lending Club’s own model.
- **No macro variables**: interest rates, unemployment, etc. are absent.
- **Limited interactions**: EBM uses a small number of pairwise terms.
- **Single product / vintage window**: results may not generalise to other products or post-2015 regimes.
- **No macroeconomic stress testing** in this version.

## Next Steps

- Reject inference (augmentation or parceling).
- Add macro features and test stability across rate cycles.
- Expand interaction set and compare with pure GAM.
- Deploy a live scoring service and measure latency under load.
