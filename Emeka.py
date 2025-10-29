# ASSIGNMENT NUMBER 3
# grocery=["milk", "eggs", "cheese", "bread", "apples"]
# # You forgot to buy "eggs"
# grocery.remove("eggs")
# print(grocery)
# grocery.append("spinach")
# print(grocery)
# ASSIGNMENT NUMBER 8
# temp1=int(input('Temperature is:'))
# if temp1 >= 30:
#     print("It's HOT")
# elif temp1 <10:
#     print("It's COLD")
# else:
#     print("It's PLEASANT")
# ASSIGNMENT NUMBER 7
# invent1={"apples": 10, "bananas": 20, "oranges": 15}
# invent1['apples']-= 5 
# invent1['oranges']-= 3
# print(invent1)
# ASSIGNMENT NUMBER 1
# box=3
# slices=8
# total= box*slices
# print(f"{total} total slices")
# friends=5
# share=total/friends
# print(f'{share} proposed portions')
# share1=total//friends
# print(f'{share1} proper portions')
# remnants=total%friends
# print(f'{remnants} slices are left')
# newfriends=2
# newportions=remnants//newfriends
# print(f'{newportions} each for the friends')
# print("Create Account")
# Username = str(input('Input Username\n'))
# Password = int(input('Input Password\n'))
# print("Account Created")

# print ("Account Login")
# Input_username = str(input("Username\n"))
# Input_password = int(input("Password\n"))

# while Input_username == Username:
#     if Input_password == Password:
#      print("Login Succesful") 
#      break
    
#     else:
#      print("Incorrect Password, 1 more attempt")
#     Input_password = int(input("Password\n"))
# else:
#     print("Username does not exist")
# list1 = int(input('Input a number:'))
# while True:
#     if list1 % 2 == 0:
#         print("Even number entered")
#         done= input('\nAre you done? (yes/no): ')
#         if done == "yes":
#          print("End")
#          break
#         else: 
#          print('Try again')
#          list1 = int(input('Input a number:'))
        
#     else:
#      print("Odd number entered error")
#      break

def my_function(animal, name, age):
  print(f'I have a {age} year old, {animal}, named {name} ')
my_function('dog', 'Buddy', '5')
my_function("cat", "Emmy", "12")