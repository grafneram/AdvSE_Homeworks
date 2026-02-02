# test_task5.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task5 import first_n_books, get_student_id, favorite_books, student_db

# Test list slicing
def test_first_3_books():
    first3 = first_n_books()
    expected_titles = ["The Hunger Games", "Mistborn", "Maze Runner"]
    assert [book["title"] for book in first3] == expected_titles

# Test student Database
def test_get_existing_student_id():
    assert get_student_id("Ashley") == 1
    assert get_student_id("Cooper") == 2
    assert get_student_id("Lisa") == 3
    assert get_student_id("Rob") == 4
    assert get_student_id("Sue") == 5

# Test student that we know that we do NOT have
def test_get_nonexistent_student_id():
    assert get_student_id("ThisIsNotStudent") is None