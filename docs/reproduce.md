# Reproduce

## Step-by-step

### 1. Clone and set up the environment

```bash
git clone https://github.com/PrakharQuant/glass-box-vs-black-box-credit-pd.git
cd glass-box-vs-black-box-credit-pd
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Get the data

The project needs one large CSV file:

`data/raw/accepted_2007_to_2018Q4.csv`

**How to get it:**

1. Go to https://www.kaggle.com/datasets/wordsforthewise/lending-club
2. Download the dataset (free Kaggle account required)
3. Unzip it
4. Move the file named `accepted_2007_to_2018Q4.csv` into the `data/raw/` folder

Then run:

```bash
make data
```

(The script only checks that the file exists and is in the right place.)

### 3. Run the full pipeline

```bash
make all
```

This will:
- Process the data
- Train the three models
- Run the validation suite
- Run experiments E1–E3
- Build the MkDocs site

Or run the steps separately:

```bash
make train
make validate
make experiments
make site
```

### Laptop tip

If the full dataset is too large, edit `config.yaml` and set:

```yaml
project:
  subsample_frac: 0.1   # use 10% of the data
```

All random seeds are fixed. Every number on the site comes from files generated in `results/` and `figures/`.
