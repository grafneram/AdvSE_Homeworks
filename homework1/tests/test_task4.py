# test_task4.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task4 import calculate_discount

# Test for ints
def test_integer_discount():
    assert calculate_discount(150, 15) == 127.5       # 150 - 15%
    assert calculate_discount(500, 50) == 250         # 50% discount
    assert calculate_discount(75, 0) == 75            # no discount

# Test with floats
def test_float_discount():
    assert calculate_discount(99.99, 10) == 89.991    # 10% discount
    assert calculate_discount(123.45, 5.5) == 123.45 * 0.945

# Test different types
def test_different_types_discount():
    # Integer price, float discount
    assert calculate_discount(200, 12.5) == 175
    # Float price, integer discount
    assert round(calculate_discount(49.99, 20), 2) == 39.99
    # Float price, float discount
    assert calculate_discount(123.45, 7.25) == 123.45 * 0.9275
    # Edge cases
    assert calculate_discount(100, 0) == 100          # no discount
    assert calculate_discount(100, 100) == 0          # free