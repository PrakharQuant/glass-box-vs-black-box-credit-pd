"""Test PSI and KS on toy data."""
import numpy as np
from scipy.stats import ks_2samp

def test_ks_toy():
    a = np.random.normal(0, 1, 1000)
    b = np.random.normal(0, 1, 1000)
    ks = ks_2samp(a, b).statistic
    assert 0 <= ks <= 1

def test_psi_toy():
    # PSI = sum ( (p - q) * ln(p/q) )
    p = np.array([0.1, 0.2, 0.3, 0.4])
    q = np.array([0.15, 0.15, 0.35, 0.35])
    psi = np.sum((p - q) * np.log(p / q))
    assert psi >= 0
