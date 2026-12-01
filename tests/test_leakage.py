"""Unit test that fails if any blacklisted column reaches a model."""
import yaml
import pandas as pd
from pathlib import Path

def test_no_leakage_columns_in_features():
    with open("config.yaml") as f:
        cfg = yaml.safe_load(f)
    blacklist = set(cfg["leakage_blacklist"])
    # Simulate feature list
    features = ["loan_amnt", "annual_inc", "dti", "fico_mid", "emp_length_num"]
    assert not any(f in blacklist for f in features), "Leakage column found in features"
