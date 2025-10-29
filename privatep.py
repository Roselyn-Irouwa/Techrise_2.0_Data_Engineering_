# R=range(100)
# for num in R:
#     if num %2 == 0:
#         print(f'{num} is even')
#     else:
        # print(f'{num} is odd')
# Initialize the correct password
# correct_password = "Rosey123"

# Keep track of the number of attempts
# attempts = 0
# max_attempts = 3

# # Ask the user for a password while they still have attempts left
# while attempts < max_attempts:
#     user_input = input("Enter your password: ")

#     if user_input == correct_password:
#         print("Login successful ✅")
#         break  # Exit the loop if the password is correct
#     else:
#         attempts += 1
#         print("Incorrect password ❌")
#         if attempts < max_attempts:
#             print(f"You have {max_attempts - attempts} attempt(s) left.\n")

# # If the user runs out of attempts
# if attempts == max_attempts:
#     print("Too many failed attempts. Please try again later 🔒")
# fruits = ["apple", "banana", "cherry"]
# print("banana" in fruits)
# print(18>>3)
# print(18<<3)
# for x in "banana":
#   print(f'{x} for {x}anana') 
#   if x=='n':
#    break
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   if x == "banana":
#     break
# print(x)
fruits = ["apple", "banana", "cherry"]
for x in fruits: 
#  if x == "banana":
#   continue
 print(x[::-1])