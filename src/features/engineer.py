"""Feature engineering for interpretable PD features."""
import pandas as pd
import numpy as np

def parse_emp_length(s):
    if pd.isna(s) or s == "n/a":
        return np.nan
    if "<" in str(s):
        return 0.5
    if "10+" in str(s):
        return 10.0
    try:
        return float(str(s).split()[0])
    except:
        return np.nan

def engineer(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["emp_length_num"] = df["emp_length"].apply(parse_emp_length)
    df["earliest_cr_line"] = pd.to_datetime(df["earliest_cr_line"], format="%b-%Y", errors="coerce")
    df["credit_hist_months"] = (df["issue_d"] - df["earliest_cr_line"]).dt.days / 30.44
    df["fico_mid"] = (df["fico_range_low"] + df["fico_range_high"]) / 2
    df["loan_to_income"] = df["loan_amnt"] / df["annual_inc"].replace(0, np.nan)
    # Add more ratios as needed
    return df
