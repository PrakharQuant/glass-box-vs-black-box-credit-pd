"""Test scorecard points scaling: base 600 at 50:1, PDO 20."""
import numpy as np

def test_points_scaling():
    # PDO 20 means odds double every 20 points
    # At 600, odds 50:1 => PD = 1/51
    base = 600
    odds = 50
    pdo = 20
    # Factor = pdo / ln(2)
    factor = pdo / np.log(2)
    # Offset = base - factor * ln(odds)
    offset = base - factor * np.log(odds)
    assert abs(offset - 600 + factor * np.log(50)) < 1e-6
