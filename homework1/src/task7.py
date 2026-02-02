# task7.py
# IMPORTANT NOTE: Please ensure that you are within the env and are NOT using the play button. Use this command instead:
# - python ~/AdvSE/homeworks/homework1/src/task7.py

import os
import string 
import numpy as np

# Finds the average of list of numbers using the package NumPy. Takes a list of numeric values and returns mean
def calculate_mean(numbers):

    array = np.array(numbers)
    return np.mean(array)

# Outputs to terminal
if __name__ == "__main__":
    nums = [10, 20, 30, 40, 50]
    print(f"The mean of {nums} is {calculate_mean(nums)}")