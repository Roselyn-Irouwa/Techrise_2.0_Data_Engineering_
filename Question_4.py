# 1. Create a lambda to filter even numbers from [1,2,3,4,5,6,7,8,9,10]
# 2. Create a lambda to square all numbers in the list
# 3. Create a lambda to filter numbers greater than 50 from squared list

# Expected output:
# • Even numbers: [2, 4, 6, 8, 10]
# • Squared: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# • Greater than 50: [64, 81, 100]

list1 = [1,2,3,4,5,6,7,8,9,10]
#To filter even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, list1))

# To square all numbers
squared = list(map(lambda x: x ** 2, list1))

#To filter numbers greater than 50
greater_than_50 = list(filter(lambda x: x > 50, squared))

# Print results
print("Even numbers:", even_numbers)
print("Squared:", squared)
print("Greater than 50:", greater_than_50)
