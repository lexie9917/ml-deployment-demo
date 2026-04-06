# test/test_processor.py
from src.processor import DataProcessor
import math
import pytest

def test_mean_basic():
    p = DataProcessor([1, 2, 3, 4, 5])
    assert p.mean() == 3.0

def test_variance_basic():
    p = DataProcessor([1, 2, 3, 4, 5])
    assert math.isclose(p.variance(), 2.0, rel_tol=1e-9)

# --- Edge cases ---

def test_empty_data_raises():
    p = DataProcessor([])
    with pytest.raises(ValueError, match="Data is empty."):
        p.mean()

def test_single_value_variance_zero():
    p = DataProcessor([42.0])
    assert math.isclose(p.variance(), 0.0, rel_tol=1e-12)
