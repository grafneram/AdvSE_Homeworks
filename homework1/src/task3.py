# task3.py

# Create an if statement to check if a given number is positive, negative, or zero.
def check_number(num):
    if num > 0:
        return "positive"
    elif num < 0:
        return "negative"
    else:
        return "zero"

# Implement a for loop to print the first 10 prime numbers
def first_n_primes(n=10):
    primes = []
    candidate = 2
    while len(primes) < n:
        is_prime = True
        for i in range(2, int(candidate ** 0.5) + 1):
            if candidate % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 1
    return primes

# Create a while loop to find the sum of all numbers from 1 to 100
def sum_1_to_100():
    total = 0
    num = 1
    while num <= 100:
        total += num
        num += 1
    return total

# Outputs to terminal
if __name__ == "__main__":
    print("Check number 5:", check_number(5))
    print("First 10 primes:", first_n_primes())
    print("Sum 1 to 100:", sum_1_to_100())