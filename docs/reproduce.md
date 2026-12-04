# Reproduce

## Quick start (no 1.3 GB download)

```bash
git clone https://github.com/PrakharQuant/glass-box-vs-black-box-credit-pd.git
cd glass-box-vs-black-box-credit-pd
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

make data          # generates a small synthetic sample if the full file is missing
make all           # train, validate, experiments, site
```

The sample is ~8,000 rows and is enough to run the whole pipeline and generate the site.
Results will differ from the full dataset, but the code path is identical.

## Full dataset (optional, for real numbers)

1. Download from https://www.kaggle.com/datasets/wordsforthewise/lending-club
2. Place `accepted_2007_to_2018Q4.csv` in `data/raw/`
3. Edit `config.yaml` and change `raw_path` to `data/raw/accepted_2007_to_2018Q4.csv`
4. Re-run `make all`

## Laptop tip

Set `subsample_frac: 0.1` in `config.yaml` to use only 10% of whichever file is loaded.

All random seeds are fixed. Every number on the site comes from files generated in `results/` and `figures/`.
