import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from task6 import count_words_in_file

# Test the word count for our file named task6_read_me.txt (Expecting 104 words)
def test_task6_read_me_word_count():
    filename = os.path.join(os.path.dirname(__file__), '../src/task6_read_me.txt')
    word_count = count_words_in_file(filename)
    assert word_count == 104