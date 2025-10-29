# y=10
# x=5
# z=y+x
# print(z)
# if y <=2:
#     print(x+y)
# else:
#     print(x*y)
# int1= int(input('Enter number:'))
# if int1 >= 10 and int1 <= 20:
#  print('you have won a car')
# elif int1 >=21 and int1 <=50:
#  print ('you have won an iphone')
# else:
#  print('try again next time')
# x = range(5)
# for n in x:
#  print(n)
#EXAMPLE OF FOR LOOP 
# fruits= ['grape', 'udara', 'mango', 'pineapple', 'strawberry', 
#         'watermelon', 'banana', 'apple', 'oranges', 'guava']
# for fruit in fruits:
#     print (f'I love that {fruit} is a fruit\n')
# x=5728725
# for t in x:
#     print(f'{t}is a number')
# dict1= {'name':'Nelly', 
#         'age':'17', 
#         'class':'ss 2', 
#         'subject':'mathematics',
#          'score':[12, 33, 80 ]}
# for n in dict1:
#     print(n)
# for n in dict.values(dict1):
#     print(n)
# # MULTIPLICATION TABLE
r1 = range(0,13)
# print(r1)
# for r2 in r1:
#     print(f'1 x {r2} = {r2*1}, 2 x {r2} = {r2*2}, 3 x {r2} = {r2*3}''\n' )
# row=5
for i in r1:
    for j in r1:
        product = j*i
        print (f'{i} x {j} = {product}', end=' \t')
    print (  )
# for i in range(row):
#     print(i,end='')
#     for j in range(i):
#         print('*', end= '')
# count=1
# while count <=5: 
#     print('God is good')
#     count+=1