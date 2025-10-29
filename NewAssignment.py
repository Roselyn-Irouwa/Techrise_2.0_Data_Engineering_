#ASSIGNMENT NUMBER 1
# write a code that will print out 
# all the days of a particular month. 
# The system should be able to 
# prompt you for the year and month. 
# The value of the month should either be a 
# number or the month name

# Enter the year (e.g. 2025): 2024
# Enter the month (number or name): February


# import calendar
# months = ['January', 'February', 'March', 'April', 'May', 'June', 
# 'July', 'August', 'September', 'October', 'November', 'December']

# year = int(input("Enter year : "))
# month_input = input("Enter month (number or name): ").strip()

# # Handle both numeric and string month inputs
# if month_input.isdigit():
#     month = int(month_input)
# else:
#     month = months.index(month_input)

# print(calendar.month(year, month))


# # ASSIGNMENT NUMBER 2
# # Write a code to print out a range of months in a year. 
# # The system should be able to prompt you for a 
# # particular year, start month and end month, 
# # after which it will print out the range of calendar for the 
# # period specified. Both the start month and end month 
# # should be able to take in either the number of the month name

# import calendar

# months = ['January', 'February', 'March', 'April', 'May', 'June', 
# 'July', 'August', 'September', 'October', 'November', 'December']

# year = int(input("Enter year: "))
# start_month = input("Enter start month (number or name): ")
# end_month = input("Enter end month (number or name): ")

# # # Step 2: Convert month input to numbers
# if start_month.isdigit():
#     start = int(start_month)
# else:
#     start = months.index(start_month)

# if end_month.isdigit():
#     end = int(end_month)
# else:
#     end = months.index(end_month)

# # Step 3: Print the calendars
# print(f"\nCalendar for {calendar.month_name[start]} to {calendar.month_name[end]}, {year}\n")
# for month in range(start, end + 1):
#     print(calendar.month(year, month))


# ASSIGNMENT NUMBER 3
# Okoro and sons company is organizing a 
# lottery for the general public, each person 
# is required to buy a ticket and fill in 
# his or her NIN. The later found out that 
# so many people bought and filled more than 
# one ticket. This is because they found out 
# that there where many NINs of the same value 
# and this is against the companies policy: 
# Write a code which ensures that nobody wins 
# this lottery more than once.

import random

print("LOTTERY SYSTEM")
print("Each person must enter their NIN and Names")
print("Please note that your are only allowed to enter your NIN and no one else's")

contestants = []
nins = set()

while True:
    name = input("Enter your name (or type 'done' to finish): ")
    if name.lower() == "done":
        break
    
    nin = input("Enter your NIN: ")
    
    if len(nin) != 11 or not nin.isdigit():
        print("Invalid NIN. Please check the length and format.")
        
        
    if nin in nins:
        print(f" This NIN '{nin}' belongs to someone else and is already registered, please input your personal NIN")
        continue
    
    contestants.append({"Name": name, "NIN": nin})
    nins.add(nin)
    print(f"Welcome {name}, you have been added to the list.")
    
    
print("===No More Registration===")
print(f"Number of contestants: {len(contestants)}")

if not contestants:
    print("No contestants, lottery is closed")
    
else:
    winner = random.choice(contestants)
    print("🎉🎉🎉And the winner is 🎉🎉🎉")
    print(f"Name: {winner}",)
    # print(f"NIN: {winner[nin]}")sam
    
    print("Winner Produced, Lottery is Closed!!!")

# ASSIGNMENT NUMBER 4A
# write a code to print out the first n 
# numbers of a fibonacci sequence.




# # ASSIGNMENT NUMBER 5
# import math
# def fact1(n):
#         return (math.factorial(n))
# number =  5
# print(fact1(number))
