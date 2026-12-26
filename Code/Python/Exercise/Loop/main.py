


# Nested Loops
# for i in range(1, 3):
#     for j in range(1, 4):
#         print(i, j)


# Multiplication Table
# for i in range(1, 4):
#     for j in range(1, 4):
#         print(i * j, end=' ')
#     print()


# break
# for number in range(1, 20):
#     if number == 10:
#         break
#     print(number)


# continue
# for number in range(1, 11):
#     if number % 2 == 0:
#         continue
#     print(number)


# pass វាប្រើសម្រាប់ដាក់ជំនួស Code ដែលមិនទាន់បានសរសេរ ដើម្បីឱ្យ Python Syntax នៅត្រឹមត្រូវ។
# for i in range(1, 4):
#     if i == 2:
#         pass
#     print(i)


# for i in range(1, 6):
#     print(i)
# else:
#     print("Loop end")



#_______________________________________________#
#________Excercise___________#



# number print 1 to 50
# for i in range(1, 51):
#     print(i)


# # countdown
# count = 20
# while count >= 1:
#     print(count)
#     count -= 1
# print('Countdown Finished!')


# # even odd number
# for x in range(1, 31):
#     if x % 2 == 0:
#         print(f'Even: {x}')
#     else:
#         print(f'Odd: {x}')


# sum calculator
# count = 0
# for num in range(1, 101):
#     count += num
# print(count)


# Multiplication Table
# number = int(input('Enter your number: '))
# for x in range(1, 11):
#     print(f'{number} x {x} = {number*x}')
    

# find number
# numbers = [12, 45, 23, 67, 89, 34, 90]
# for number in numbers:
#     print(number)
#     if number == 67:
#         break
# else:
#     print('Not Found')


# Skip Multiples of 3
# for i in range(1, 31):
#     if i % 3 == 0:
#         continue
#     print(i)

 
# Password Attempts
# count = 1
# while count <= 3:

#     password = input('Enter your password: ')
#     if password == 'python123':
#         print('Login Success.')
#         break
#     print('Incorrect Password.')
#     count += 1
# else:
#     print('Account Locked!')


# Calculate Factorial
# number = int(input('Enter your number: '))
# result = 1
# for i in range(number, 0, -1):
#     result *= i
# print(result)


# text = input('Enter your text: ')
# for txt in range(text):
#     print(txt)


# counter charater
# text = input('Enter text: ')
# count = 0
# for char in text:
#     if char != ' ':
#         count += 1
# print('Charater:', count)


# Nested Loop Pattern
# for i in range(1, 5):
#     for j in range(1, 5):
#         print('*', end='')
#     print()


# prime number
# number = int(input('Enter number: '))
# if number <= 1:
#     print(number, 'is Not Prime')
# else:
#     for i in range(2, number):
#         if number % i == 0:
#             print(number, 'is Not Prime')
#             break
#     else:
#         print(number, 'is Prime number')





























