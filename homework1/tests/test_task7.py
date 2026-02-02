# test_task7.py

# test_task7.py

import pytest
from task7 import calculate_mean

def test_calculate_mean_basic():
    """
    Test calculate_mean with a list of positive integers.
    Expected mean: 3.0
    """
    numbers = [1, 2, 3, 4, 5]
    assert calculate_mean(numbers) == 3.0

def test_calculate_mean_negative():
    """
    Test calculate_mean with a list of negative integers.
    Expected mean: -3.0
    """
    numbers = [-1, -2, -3, -4, -5]
    assert calculate_mean(numbers) == -3.0

def test_calculate_mean_float():
    """
    Test calculate_mean with a list of floating point numbers.
    Use pytest.approx for approximate comparison.
    Expected mean: 2.5
    """
    numbers = [1.5, 2.5, 3.5]
    assert calculate_mean(numbers) == pytest.approx(2.5)