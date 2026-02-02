# task6.py

import os
import string  # Needed for punctuation removal

def count_words_in_file(filename):
    """
    Counts the number of words in a text file, ignoring punctuation.

    Args:
        filename (str): Path to the text file.

    Returns:
        int: Number of words in the file. Returns 0 if file is not found.
    """
    try:
        with open(filename, 'r') as f:
            text = f.read()  # Read the entire file

        # Remove punctuation using str.translate
        translator = str.maketrans('', '', string.punctuation)
        text = text.translate(translator)

        # Split by whitespace and count words
        words = text.split()
        return len(words)

    except FileNotFoundError:
        # If the file is missing, print error and return 0
        print(f"Error: File '{filename}' not found.")
        return 0  # Must be indented inside except block!

# Only run this if script is executed directly
if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(script_dir, "task6_read_me.txt")
    word_count = count_words_in_file(filename)
    print(f"Word count in {filename}: {word_count}")