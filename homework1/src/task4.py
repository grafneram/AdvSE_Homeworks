# task4.py

# Calculates the final price of a product after applying a given discount percentage inside of a function named calculate_discount
# The function should accept any numeric type for price and discount.
def calculate_discount(price, discount):

    return price * (1 - discount / 100)

# Outputs to terminal
if __name__ == "__main__":
    print("Original price 100, discount 10%:", calculate_discount(100, 10))
    print("Original price 49.99, discount 5%:", calculate_discount(49.99, 5))