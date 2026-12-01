#!/usr/bin/env python
"""Download Lending Club accepted loans dataset.

The widely used Kaggle mirror (wordsforthewise/lending-club) requires a Kaggle account.
Alternatively, download manually from:
https://www.kaggle.com/datasets/wordsforthewise/lending-club

Place the CSV as data/raw/accepted_2007_to_2018Q4.csv

This script provides a placeholder and verification.
"""
import os
import sys
from pathlib import Path

def main():
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    target = raw_dir / "accepted_2007_to_2018Q4.csv"
    if target.exists():
        print(f"Data already present at {target}")
        return
    print("""
Please download the Lending Club dataset manually:
1. Go to https://www.kaggle.com/datasets/wordsforthewise/lending-club
2. Download accepted_2007_to_2018Q4.csv
3. Place it in data/raw/

Or use the Kaggle API after configuring credentials:
    kaggle datasets download -d wordsforthewise/lending-club -p data/raw --unzip
""")
    sys.exit(1)

if __name__ == "__main__":
    main()
