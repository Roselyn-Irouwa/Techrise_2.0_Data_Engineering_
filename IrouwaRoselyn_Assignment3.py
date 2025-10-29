# ASSIGNMENT NUMBER 1
# Using the concept of for loop, 
# do a multiplication table from one to twelve i.e. over the range 1, 13
print("    ", end="")
for i in range(1, 13):
    print(f"{i:4}", end="")
print("\n" + "-" * 52)
for i in range(1, 13):
    print(f"{i:2} |", end="")
    for j in range(1, 13):
        print(f"{i*j:4}", end="")
    print()
# ASSIGNMENT NUMBER 2 
# Using the concept of while loop, 
# write the code for a password checker. 
# The code will initialize a password and 
# allow the user to input a password into the system, 
# while the users password does not match the already 
# initialized one after three attempt, the user will 
# receiver a message to try again later but if the users
# password matches the initialized password before the 
# maximum attempt is exhausted, the user receives a login 
# successful message.
correct_password = "Rosey123"
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    user_input = input("Enter your password: ")
    if user_input == correct_password:
        print("Login successful")
        break 
    else:
        attempts += 1
        print("Incorrect password")
        if attempts < max_attempts:
            print(f"You have {max_attempts - attempts} attempt(s) left.\n")
if attempts == max_attempts:
    print("Too many failed attempts. Please try again later")