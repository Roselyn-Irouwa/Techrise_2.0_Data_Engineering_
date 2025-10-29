# x=20
# y=50
# a =x+y
# print(a)
# print(type (x)) 
# print(float(y))
# room106= ['Chichi', 'Goody', 'rose', 'Mary', 'Favour', 'Esther']
# print(room106)
# print(room106[3])
# room106[3]= 'Beauty'
# print(room106)
# intA = 'obi'
# print(intA)
# var1= 5
# print(var1)
# var1= 'ada'
# print(var1)
# name = "John"  
# age = 20  
# is_student = True  
# print(name)  
# a = True  
# # display the value of a  
# print(a)  
# # display the data type of a  
# print(type(a))  
# str1 = 'HELLO'
# str2 = 'WORLD'
# print(str1 + str2)
# string1 = '12345'
# num1= int(string1)
# print(str1 + string1)
# print(num1)
# import time

# # Function to create a list based on user input
# def create_list(list_name):
#     lst = []
#     while True:
#         item = input(f"Enter an item for {list_name}: ")
#         lst.append(item)
#         done = input("Are you through? (yes/no): ").strip().lower()
#         if done == 'yes':
#             break
#     return lst

# # Create first list
# print("Let's create the first list.")
# list1 = create_list("list1")

# # Create second list
# print("\nNow, let's create the second list.")
# list2 = create_list("list2")

# # Check if both lists have the same length
# if len(list1) != len(list2):
#     print("\nLength of lists don't match. Program terminating.")
# else:
#     print("\nLengths match. Proceeding", end="")
#     for _ in range(3):
#         time.sleep(1)
#         print(".", end="")
#     print()
#     # Create dictionary
#     result_dict = dict(zip(list1, list2))
#     print("\nHere is the dictionary created from both lists:")
#     print(result_dict)
x=9
x+=21
print(x)
x1=50
y1=100
z1=200
print((x1/y1)*z1)
x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)