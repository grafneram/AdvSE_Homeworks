# test_task7.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task7 import calculate_mean

# Test with pos ints, expecting 3.0
def test_calculate_mean_basic():
    numbers = [1, 2, 3, 4, 5]
    assert calculate_mean(numbers) == 3.0

# Test with negative ints, expecting -3.0
def test_calculate_mean_negative():
    numbers = [-1, -2, -3, -4, -5]
    assert calculate_mean(numbers) == -3.0

# Test with floats, expecting 2.5
def test_calculate_mean_float():
    numbers = [1.5, 2.5, 3.5]
    assert calculate_mean(numbers) == 2.5