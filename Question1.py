# Coding Question 1: Temperature Converter Function (10 points)
# *
# Write two functions:

# 1. celsius_to_fahrenheit(celsius) - converts Celsius to Fahrenheit
# 2. fahrenheit_to_celsius(fahrenheit) - converts Fahrenheit to Celsius

# Formula: F = (C × 9/5) + 32
# Formula: C = (F - 32) × 5/9

# Test your functions with:
# • celsius_to_fahrenheit(0) should return 32.0
# • fahrenheit_to_celsius(98.6) should return 37.0
#CONVERTING CELSIUS TO FAHRENHEIT
def celsius_to_fahrenheit(celsius):
   F= ((celsius* (9/5)) + 32)
   return F
print (celsius_to_fahrenheit(0))
print(celsius_to_fahrenheit(3))

#CONVERTING FAHRENHEIT TO CELSIUS
def fahrenheit_to_celsius(fahrenheit):
   C=((fahrenheit-32) * 5/9)
   return C
print (fahrenheit_to_celsius(98.6))