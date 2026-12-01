"""Data pipeline: load, filter, split, save processed data.

Right-censoring fix: keep only 36-month loans issued up to end of 2015
so every loan has had time to mature.
"""
import yaml
from pathlib import Path
import pandas as pd
import numpy as np

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def main():
    cfg = load_config()
    full = Path(cfg["data"].get("full_path", "data/raw/accepted_2007_to_2018Q4.csv"))
    sample = Path(cfg["data"]["raw_path"])
    raw_path = full if full.exists() else sample
    if not raw_path.exists():
        raise FileNotFoundError(f"Run make data first. Missing {raw_path}")
    
    print(f"Loading {raw_path}")
    df = pd.read_csv(raw_path, low_memory=False)
    # Target definition
    pos = cfg["target"]["positive"]
    neg = cfg["target"]["negative"]
    df = df[df["loan_status"].isin(pos + neg)].copy()
    df["default"] = df["loan_status"].isin(pos).astype(int)
    
    # Censoring fix
    df["issue_d"] = pd.to_datetime(df["issue_d"], format="%b-%Y", errors="coerce")
    df = df[df["term"].str.contains("36")].copy()
    df = df[df["issue_d"].dt.year <= cfg["data"]["max_issue_year"]].copy()
    
    # Time-based splits
    train = df[df["issue_d"].dt.year.isin(cfg["data"]["train_years"])]
    val = df[df["issue_d"].dt.year.isin(cfg["data"]["val_years"])]
    test = df[df["issue_d"].dt.year.isin(cfg["data"]["test_years"])]
    
    out = Path(cfg["data"]["processed_path"])
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out)
    print(f"Processed {len(df)} loans. Train/Val/Test sizes: {len(train)}/{len(val)}/{len(test)}")

if __name__ == "__main__":
    main()
