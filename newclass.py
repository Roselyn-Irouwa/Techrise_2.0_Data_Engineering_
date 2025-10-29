# print('HELLO WORLD')
# string1='Adaugo is beautiful'
# print(type(string1))
# fl1= 50.5
# print(type(fl1))
# int1= 27
# print(type(int1))
# list1=['dera', 'chibi', 'nono', 'uju']
# print(list1)
# string2='235463'
# print(int(string2))
# dict1={'name':'chidi', 'age':42, 'gender': 'male'}
# print(dict1)
# dict1[0]= 'farm'
# print(dict1)
#list2=['Obi','ada', 26, 37, 55, 'grace', 20, 36]
# print(list2[-4:-1])
# print(list2[:-5])
# print(list2[1:-3:2])
# str2='ada'
# print(str2*2)
# str3='HELLO '
# str4='WORLD'
# print(str3+str4)
# strr= 'Amara is beautiful'
# print(strr[3:15])
# w=(5,)
# print(w)
# tup1=(2,3,5,7,9)
# tup1=list(tup1)
# print(tup1)
# tup1[2]=35
# tup1=tuple(tup1)
# print(tup1)
# set1={3.8, 'obi', 5, 6, 7}
# set1=list(set1)
# list2.append(5)
# print(list2)
# list2.pop(5)
# print(list2)
# print(range(5))
# print(dict1['name'])
# set1={2,3,3,5,7,5,9,2}
# print(set1)
# set2={'ada', 'grace', 'Ada', 'mike'}
# print(set2)
# print(ord('a'))
# print(ord('A'))
# print(bin(97))
# print(bin(65))
# x = 15
# y = 4
# print(x + y)
# print(x - y)
# print(x * y)
# print(x / y)
# print(x % y)
# print(x ** y)
# print(x // y)
# import time  # for the one-second pause

# # Function to collect items for a list
# def collect_list(list_name):
#     items = []
#     while True:
#         entry = input(f"Enter an item for {list_name}: ")
#         items.append(entry)
#         done = input("Are you through? (yes/no): ").strip().lower()
#         if done == 'yes':
#             break
#     return items


# # Step a: Collect first list
# print("Let's populate the first list:")
# list1 = collect_list("list1")

# # Step b: Collect second list
# print("\nNow let's populate the second list:")
# list2 = collect_list("list2")

# # Step c: Check if lengths match
# if len(list1) != len(list2):
#     print("\nLength of lists don't match. Program terminating.")
# else:
#     # Step d: Lengths match
#     print("\nLengths match. Proceeding", end="")
#     for _ in range(3):
#         print(".", end="", flush=True)
#         time.sleep(1)

#     # Step e: Create a dictionary from both lists
#     my_dict = dict(zip(list1, list2))

#     # Display the resulting dictionary
#     print("\n\nHere is the dictionary created from both lists:")
#     print(my_dict)
# list=[90, 91, 34, 140,120, 70, 18]
# for item in list:
#     if item >= 100:
#         print(f'{item} is healthy' )
#     else:
#         print(f'{item} is not healthy')
t=range(50)
print(t)
for number in t:
    if number%2 == 0:
        print(f'{number} is even')
    # else:
    #     print(f'{number} is odd')
# r="alice olisa" 
# Firstname =r.split(" ")[0].capitalize()
# Lastname = r.split(" ")[1].capitalize()
# # print(Firstname.capitalize())
# # print(Lastname.capitalize())
# print(Firstname)
# print(Lastname)
# print(r.replace("olisa", "emeka"))
# print(newr)
# print(r.sw)
# x=[2,3,1,3,4,5,9,22,19,0,1,6]
# print(len(x))
# print(min(x))
# print(max(x))
x=10
if x > 0:
    print('x is positive')
elif x == 0:
    print ('x is zero')
else:
    print('x is negative')
lst =[1,2,3,4,5,6,7,8,9]
for num in lst:
    if num > 4:
        print(num)
# for number in t:
#     if number%2 == 0:
#         print(f'{number} is even')
t=range(50)
even = []
for l in t:
    if l % 2==0 and 1>0:
         even.append(l)
even.append(50)
print(even)
HR=[150, 160, 110, 90, 100, 120, 91, 94, 
    96, 153, 200, 270, 20, 16, 112, 115, 125]
Newborn = []
for r in HR:
    if r >=125 and r <=155:
       Newborn.append(r)
print(Newborn)
Children = []
for r in HR:
    if r >=110 and r <=121:
        Children.append(r)
print(Children)
Adults = []
for r in HR:
    if r >=90 and r <= 100: 
        Adults.append(r)
print(Adults) 
Outliers = []
for r in HR:
    if r <=20 or r >=160:
      Outliers.append(r)
print(Outliers)