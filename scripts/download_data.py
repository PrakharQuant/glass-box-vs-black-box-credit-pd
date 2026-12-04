#!/usr/bin/env python3
"""Download or generate Lending Club data.

Full dataset (1.3 GB): https://www.kaggle.com/datasets/wordsforthewise/lending-club
  → place as data/raw/accepted_2007_to_2018Q4.csv

If the full file is missing, this script generates a small synthetic sample
(data/raw/accepted_sample.csv) so the pipeline can still run.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

def generate_sample(path: Path, n: int = 8000):
    np.random.seed(42)
    years = [2007,2008,2009,2010,2011,2012,2013,2014,2015]
    issue_years = np.random.choice(years, n, p=[0.02,0.03,0.05,0.08,0.12,0.15,0.18,0.20,0.17])
    issue_months = np.random.choice(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'], n)
    issue_d = [f"{m}-{y}" for m,y in zip(issue_months, issue_years)]
    term = np.random.choice([' 36 months',' 60 months'], n, p=[0.75,0.25])
    loan_status = np.random.choice(
        ['Fully Paid','Charged Off','Current','Late (31-120 days)','Default'],
        n, p=[0.70,0.18,0.08,0.03,0.01]
    )
    fico_low = np.random.randint(640, 780, n)
    fico_high = fico_low + np.random.randint(10, 40, n)
    data = {
        'loan_amnt': np.random.randint(1000, 35000, n),
        'term': term,
        'int_rate': np.round(np.random.uniform(5.0, 25.0, n), 2),
        'grade': np.random.choice(list('ABCDEFG'), n, p=[0.15,0.25,0.25,0.15,0.10,0.07,0.03]),
        'sub_grade': np.random.choice([f'{g}{i}' for g in 'ABCDEFG' for i in range(1,6)], n),
        'emp_length': np.random.choice(['< 1 year','1 year','2 years','3 years','4 years','5 years','6 years','7 years','8 years','9 years','10+ years','n/a'], n),
        'home_ownership': np.random.choice(['RENT','MORTGAGE','OWN'], n, p=[0.4,0.5,0.1]),
        'annual_inc': np.random.randint(20000, 200000, n),
        'verification_status': np.random.choice(['Verified','Source Verified','Not Verified'], n),
        'issue_d': issue_d,
        'loan_status': loan_status,
        'purpose': np.random.choice(['debt_consolidation','credit_card','home_improvement','other','major_purchase'], n),
        'dti': np.round(np.random.uniform(0, 35, n), 2),
        'earliest_cr_line': [f"{m}-{y}" for m,y in zip(
            np.random.choice(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'], n),
            np.random.randint(1985, 2015, n)
        )],
        'fico_range_low': fico_low,
        'fico_range_high': fico_high,
        'inq_last_6mths': np.random.randint(0, 8, n),
        'open_acc': np.random.randint(2, 25, n),
        'pub_rec': np.random.randint(0, 3, n),
        'revol_bal': np.random.randint(0, 50000, n),
        'revol_util': np.round(np.random.uniform(0, 100, n), 1),
        'total_acc': np.random.randint(5, 50, n),
        'initial_list_status': np.random.choice(['f','w'], n),
    }
    df = pd.DataFrame(data)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Generated sample: {path} ({len(df)} rows, {path.stat().st_size/1e6:.1f} MB)")

def main():
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    full = raw_dir / "accepted_2007_to_2018Q4.csv"
    sample = raw_dir / "accepted_sample.csv"

    if full.exists():
        print(f"✓ Full data found: {full} ({full.stat().st_size/1e9:.2f} GB)")
        return

    if not sample.exists():
        print("Full data not found. Generating a small synthetic sample so the pipeline can run...")
        generate_sample(sample)
    else:
        print(f"✓ Sample data found: {sample}")

    print("""
Note: This is a synthetic sample for testing the pipeline only.
For real results, download the full dataset from:
  https://www.kaggle.com/datasets/wordsforthewise/lending-club
and place accepted_2007_to_2018Q4.csv in data/raw/
""")

if __name__ == "__main__":
    main()
