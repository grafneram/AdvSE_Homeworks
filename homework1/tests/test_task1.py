# test_task1.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task1 import hello_world

def test_hello_world():
    assert hello_world() == "Hello, World!"
