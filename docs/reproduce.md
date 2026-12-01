# Reproduce

```bash
git clone https://github.com/PrakharQuant/glass-box-vs-black-box-credit-pd.git
cd glass-box-vs-black-box-credit-pd
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Download data (see scripts/download_data.py for instructions)
make data

# Full pipeline
make all

# Or step by step
make train
make validate
make experiments
make site
```

All random seeds are fixed. Every number on the site is produced by code from files in `results/` and `figures/`.

Subsample for laptop runs by setting `subsample_frac: 0.1` in `config.yaml`.
