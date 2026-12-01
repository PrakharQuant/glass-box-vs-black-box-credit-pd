#!/usr/bin/env python
"""Download Lending Club accepted loans dataset.

The standard source is the Kaggle dataset:
https://www.kaggle.com/datasets/wordsforthewise/lending-club

The file you need is: accepted_2007_to_2018Q4.csv

This script only verifies that the file is present.
You must download it yourself (Kaggle requires an account).
"""
import sys
from pathlib import Path

def main():
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    target = raw_dir / "accepted_2007_to_2018Q4.csv"
    
    if target.exists():
        print(f"✓ Data found at {target}")
        print(f"  Size: {target.stat().st_size / 1e9:.2f} GB")
        return
    
    print("""
============================================================
  DATA NOT FOUND
============================================================

You need the Lending Club accepted loans file.

OPTION 1 — Manual download (recommended)
---------------------------------------
1. Go to: https://www.kaggle.com/datasets/wordsforthewise/lending-club
2. Sign in / create a free Kaggle account if needed
3. Click "Download" (the whole dataset is a zip)
4. Unzip it
5. Find the file named: accepted_2007_to_2018Q4.csv
6. Move it to: data/raw/accepted_2007_to_2018Q4.csv

OPTION 2 — Kaggle API (if you have it set up)
--------------------------------------------
  kaggle datasets download -d wordsforthewise/lending-club -p data/raw --unzip

After the file is in place, re-run:
  make data

Note: The file is ~1.5–2 GB. Make sure you have disk space.
============================================================
""")
    sys.exit(1)

if __name__ == "__main__":
    main()
