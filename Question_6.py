# Write a function print_multiplication_table(number, upto=10) that:

# • Takes a number and optional 'upto' parameter (default 10)
# • Prints multiplication table for that number
# • Format: "5 × 1 = 5"

# Use a for loop with range().

# Test with:
# • print_multiplication_table(7)
# • print_multiplication_table(3, 5)

def print_multiplication_table(number, upto=10):    
    for num in range(1, upto + 1):
        print(f"{number} x {num} = {number * num}")

print_multiplication_table (7)
print_multiplication_table (3, 5)
print_multiplication_table(5)