# list1 = int(input('Input a number:'))
# list2 = [ ]
# # list3 = []
# # for inte in list1:
# #     if inte < 0:
# #         print("Error")
# #         break
    
# #     print(inte)
# for inte in list1:
#     if inte % 2 == 0:
#         list2.append(list1)
#         print("Even number entered")
#         done= input('\nAre you done? (yes/no): ')
#         if done == "yes":
#              print("End")
#         else: 
#              print(list1)
        
#     else:
#     #     # list3.append(inte)
#         print("Odd number entered error")
#         exit
# print(list3)
def greet(*name):
    return "HELLO", name
# greet("Ada", 'Onuoha', "Obi" ,end='')
print()

a=5
b=6
def multi(n, x):
    '''This is for multiplication'''
    return (n*x)
# multi(2, 3, 4)

def square(a):
    output= a**2
    return (output)
square(2)
def multi (c, f):
    move = (c*4) + (f-4)
    print(move)
multi (4,6)
def fruits(fruit1, fruit2):
    return(f'I like {fruit1} but I love {fruit2} more')

x=fruits('banana', 'udara')
# fruits('dates', "mango")
print(f'The fruits I love: {x}')
def add (n,m):
    return (n*m)
print(add(8,5))
price=200
def discount(price, percentage):
    d= price * (percentage/100)
    sellingp = price - d
    return sellingp
print (discount)
# print(int(discount(400, 20)))
# print(int(discount(500, 20)))
# print(int(discount(1000, 20)))
# def add(*args):
#     total= sum(args)
#     return total
# y=add(10, 20, 30)
#print(y)
def user_profile(**details): # **means key or value pair
    profile={}
    for key, value in details.items():
        profile[key]=value
    return profile
user = user_profile(name='John', age= 12)
print(user)
