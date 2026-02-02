# test_task3.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task3 import check_number, first_n_primes, sum_1_to_100

# ---------- Test check_number ----------
def test_check_number_positive():
    assert check_number(100) == "positive"

def test_check_number_negative():
    assert check_number(-100) == "negative"

def test_check_number_zero():
    assert check_number(0) == "zero"

# ---------- Test first_n_primes ----------
def test_first_10_primes():
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert first_n_primes() == expected

# ---------- Test sum_1_to_100 ----------
def test_sum_1_to_100():
    assert sum_1_to_100() == 5050