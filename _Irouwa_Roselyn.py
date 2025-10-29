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
#     # print()
#     # Create dictionary
#     result_dict = dict(zip(list1, list2))
#     print("\nHere is the dictionary created from both lists:")
#     print(result_dict)
# # x=3 ,2, 4
# # y= 7, 5, 8
# # x_y= dict(zip(y,x))
# # print(x_y)
# x='15'
# y=5
# print(f'{x+y}')
# name="Hello"
# print(name[::-1].lower)
# a=1
# b=2
# while a<2:
#     b+=1
#     while b>a:
#         print("Hello")
#         b=b+1
#         print ("Hey")
#         a=a+1
#     a+=1
#     b+=1
#     break
scores = [45, 70, 90, 55, 100, 80]

passed = 0
failed = 0

for score in scores:
    if score >= 60:
        passed += 1
    else:
        failed += 1

print("Passed:", passed)
print("Failed:", failed)
