# RETIREMENT AGE CALCULATOR
'''CONDITIONALS METHOD'''
# worker_age= input("Enter worker's age:").strip()
# if worker_age.isdigit():
#     age=int(worker_age)
#     retirement_age = age + 35
#     print (f"Worker's retirement age is = {retirement_age}")
# else:
#     print ("You must input a number")

'''TRY AND EXCEPT METHOD'''
# try:
#     value= int(input("Enter a number: "))
#     result = 100/value
#     print (result)
# except ZeroDivisionError:
#     print('You cannot divide by 0!')
# except ValueError:
#     print ("Input a digit!")
# finally:
#     print('😒')

'''RAISE METHOD'''
# try:
#     worker_age= input("Enter worker's age:").strip()
#     if not worker_age.isdigit(): 
#         raise ValueError ('Enter age in figure')
#     age = int(worker_age)
#     if not 18 <= age <= 25:
#         raise ValueError ('Worker\'s age must be between 18 and 25')
# except ValueError as e:
#     print (f'Enter correct information: {e}')
# else:
#     retirement_age= age + 35
#     print(f'you will retire at age {retirement_age} years old')
# finally:
#     print('🎊')

#OPEN USER FORM
# try:
#     user_data= open('data.txt', 'r')
#     content = user_data.read()

# except FileNotFoundError:
#     print('FILE NOT FOUND')

# finally:
#     print ('Closing file....')

# EVEN NUMBER COLLECTION
class ZeroError (Exception):
    '''This is the error raised if the number is zero'''
    pass
even_numbers= [ ]
while True:
    try:
        input1 = input('Enter a number: ').strip()
        if not input1.isdigit():
            raise ValueError ('Input a digit')
        number = int(input1)
        if number == 0 :
            raise ZeroError ('Enter number greater than 2')
        elif number % 2 != 0:
          raise ValueError ('NOT AN EVEN NUMBER') 
    except ZeroError as d:
        print(f'Zero Error {d}')
    except ValueError as e:
        print(f"Enter valid information: {e} " )
        break
    else:
        even_numbers.append(number)
        print(f" {even_numbers} EVEN NUMBERS!")

# finally:
# print('Hurray')



