# Write three functions using nested loops:

# 1. print_right_triangle(rows) - prints right triangle of stars
#    Example (rows=4):
#    *
#    **
#    ***
#    ****

# 2. print_pyramid(rows) - prints centered pyramid
#    Example (rows=3):
#      *
#     ***
#    *****

# 3. print_number_pyramid(rows) - prints number pyramid
#    Example (rows=3):
#    1
#    12
#    123

def print_right_triangle(rows):
    """Prints a right triangle of stars."""
    for i in range(1, rows + 1):
        for j in range(i):
            print("*", end="")
        print()  

def print_pyramid(rows):
    """Prints a centered pyramid of stars."""
    for i in range(1, rows + 1):
        # Print spaces first
        for space in range(rows - i):
            print(" ", end="")
        # Then print stars
        for star in range(2 * i - 1):
            print("*", end="")
        print()


def print_number_pyramid(rows):
    """Prints a number pyramid."""
    for i in range(1, rows + 1):
        for num in range(1, i + 1):
            print(num, end="")
        print() 

print("Right Triangle:")
print_right_triangle(4)

print("\nPyramid:")
print_pyramid(3)

print("\nNumber Pyramid:")
print_number_pyramid(3)