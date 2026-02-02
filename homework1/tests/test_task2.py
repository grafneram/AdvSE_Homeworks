# test_task2.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task2 import get_int, get_float, get_string, get_bool

#We expect a value of 100
def test_int():
    assert get_int() == 100 

#We expect a value of 3.5
def test_float():
    assert get_float() == 3.5

#We expect a value of Ashley
def test_string():
    assert get_string() == "Ashley"

#We expect a value of True for boolean
def test_bool():
    assert get_bool() is True