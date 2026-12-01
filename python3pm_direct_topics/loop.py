# what is loop?
# loop is repeating action until a condition is met.
# there are two types of loop:
# 1.for loop        2. while loop         3. nested loop

# what is for loop?
# for loop is a loop that use a variable to iterate through a list or range of numbers or sequence of characters.

# x = 1
# while x<= 10:
    # print(x)
    # x += 1

# x = 10
# while x>= 1:
#     print(x)
#     x -= 1

# x = 1
# while x <= 10:
#     print("Suvam")
#     x += 1

# num=[10,20,30,40,50]
# total = len(num)
# x = 0
# while x< total:
#     print(num[x])
#     x+=1

# data=[1,2,3,4,5,6,7,8,9,10]
# total = len(data)
# x = 0
# while x< total:
#     if data[x] % 2 == 0:
#         print(data[x])
#     x += 1

# data=[1,2,3,4,5,6,7,8,9,10]
# total = len(data)
# x = 0
# while x< total:
#     if data[x] % 2 != 0:
#         print(data[x])
#     x += 1

# a = 1
# while a <= 10:
#     print(f"{2}x{a}={2*a}")
#     a += 1

# a = int(input("Enter any number:"))
# b = 1 
# while b<= 10:
#     print(f"{a}x{b}={a*b}")
#     b += 1


# syntax
# for variable in list:
# do something'
#  example

# users=['ram','shyam','hari','sita','gita']
# for name in users:
#     print(name)

# numbers = [1,2,3,4,5,6,7,8,9,10]
# for num in numbers:
#     if num%2==0:
#         print(num)

# range is inbuilt function
# start, stop, step

# print(range(10))

# for a in range(10):
#     print(a)

# for a in range(1,11,3):
#     print(a)

# for a in range(1,11):
#     print(a)
# for b in range(10,0,-1):
    # print(b)

# data=['ram','shyam','hari','sita','gopal']
# for name in data:
#     if name=='ram' or name=='hari' or name=='gopal':
#         print(name)

# data=[
# ['ram','shyam','hari','sita','gopal'],
# ['laxmi','madan','diyan','bimal','sophia'],
# ]
# 2x5
# names: row
# name: column

# for names in data:
#     for name in names:
#         print(name)

# for a in range(1,11):
#     for b in range(1,11):
#         print(f"{a}x{b} = {a*b}")

# for a in range(2,3):
#     for b in range(1,11):
#         print(f"{a}x{b} = {a*b}")

# for a in range(2,3):
#     for b in range(2,3):
#         print(f"{a}x{b} = {a*b}")


# data = [
# [1,2,3,4,5],
# [6,7,8,9,10],
#        ]
# for num in data:
#     for numbers in num:
#         print(numbers)


# num_of_student = int(input("Number of students:"))
# x = 1
# total_marks=[]
# while x<= num_of_student:
#     print(f"====Students: {x}====")
#     for mark in range(1):
#         nep = int(input("Enter nepal marks:"))
#         eng = int(input("Enter english marks:"))
#         math = int(input("Enter math marks:"))
#         sci = int(input("Enter scince marks:"))
#         soc = int(input("Enter social marks:"))
#         total = nep+eng+math+sci+soc
#         total_marks.append(total)
#     x+= 1

# for total in total_marks:
#     percentage = total/5
#     if percentage>=80:
#         print(f"Total: {total}  Percentage: {percentage} Grade: A+")
#     elif percentage>=60:
#         print(f"Total: {total}  Percentage: {percentage} Grade: A")
#     elif percentage>=50:
#         print(f"Total: {total}  Percentage: {percentage} Grade: B")
#     elif percentage>=40:
#         print(f"Total: {total}  Percentage: {percentage} Grade: C")
#     else:
#         print(f"Total: {total}  Percentage: {percentage} Grade: D")



# users =['ram','sita','hari','ram','gita','hari']
# user = set(users)
# for data in user:
#     print(data)

# users =['ram','sita','hari','ram','gita','hari']
# new_users = []
# for name in users:
#     if name not in new_users:
#         new_users.append(name)
#         print(new_users)

# data=[
# [12,34,54,45,56],
# [34,56,67,78,89],
# [23,45,56,67,78],
# ]
# x=0
# while x<len(data):
#     a=0
#     while a<len(data[x]):
#         print(data[x][a])
#         a+=1
#     x+=1
# 0,0
# 0,1
# 0,2
# 0,3
# 0,4
# 0,5
# 1,0
# and till len(data)
# if print(data[0])
# it will output 12
# like that x is all 3 rows and it will go till end of len.

# data=[
# [12,34,54,45,56],
# [34,56,67,78,89],
# [23,45,56,67,78],
# ]
# x = 0
# total = 0
# while x < len(data):
#     a = 0
#     while a<len(data[x]):
#         total+=data[x][a]
#         a+=1
#     x += 1
# print(total)




# students=[
#     {'name':'ram','gender':'male','status':True},
#     {'name':'hari','gender':'male','status':False},
#     {'name':'laxmi','gender':'female','status':True},
#     {'name':'sita','gender':'female','status':False},
#     {'name':'sophia','gender':'female','status':False},
#     {'name':'rita','gender':'female','status':False},  
# ]
# total_students=len(students)
# total_male_students=0
# total_female_students=0
# total_active_male=0
# total_inactive_male=0
# total_active_female=0
# total_inactive_female=0

# for student in students:
#     if student("gender")=="male"

# Later



# users = [
# {'username': 'ram','password': 'ram123'},
# {'username': 'sita', 'password': 'sita123'},
# ]

# username = input("Enter your username:")
# password = input("Enter your password:")
# login_success = False
# for user in users:
#     if user['username'] == username and user['password'] == password:
#         login_success = True

# if login_success:
#     print("Login success.")
# else:
#     print("Username and password does not match.")


# students=[
# {'name':'ram','email':'ram@gmail.com','address':'kathmandu'},
# {'name':'sita','email':'sita@gmail.com','address':'pokhara'},
# {'name':'hari','email':'hari@gmail.com','address':'biratnagar'},
# {'name':'gita','email':'gita@gmail.com','address':'kathmandu'},
# ]
# search = input("Enter name or email or address:")
# status=False
# for student in students:
#     if student['name']==search or student['address']== search:
#         print(student)
#         status = True

# if status!=True:
#     print("No data found")



# products=[
# {'name':'apple', 'price': 200, 'quantity': 10},
# {'name':'mango', 'price': 100, 'quantity': 20},
# {'name':'banana', 'price': 50, 'quantity': 30},
# {'name':'orange', 'price': 100, 'quantity': 40},
# ]
# for product in products:
#     product['total_price'] = product['price'] * product['quantity']
#     print(product)



# productsData = [
#     {
#         'category_name': 'Fruits',
#         'items': ['apple', 'mango', 'banana', 'orange'],
        
#     },
#     {
#         'category_name': 'Vegetables',
#         'items': ['potato', 'tomato', 'onion', 'cabbage']
#     },
#     {
#         'category_name': 'Grocery',
#         'items': ['rice', 'dal', 'salt', 'masala']
#     }
# ]
# for product in productsData:
#     print(f"Category Name: {product['category_name']}")
#     print(f"Items: {product['items']}")
#     print(f"Total Items: {len(product['items'])}")
#     print("===================================")


# numbers=[
# [1,2,3,4,5,],
# [9,10,11,12,20],
# [19,99,85,83,70],
# [11,112,13,14,15],
# ]
# x=0
# total=0
# while x < len(numbers):
#     if x==0:
#         total+=sum(numbers[x])
#     if x==len(numbers)-1:
#         total+=sum(numbers[x])
                
#     x+=1
# print(total)


# numbers=[
# [1,2,3,4,5,],
# [9,10,11,12,20],
# [19,99,85,83,70],
# [11,112,13,14,15],
# ]
# x=0
# total=0
# for num in numbers:
#     if x==0:
#         for a in num:
#             total+=a
#     if x==len(numbers)-1:
#         total+=sum(num)
#     x+=1
# print(total)




# numbers=[
# [1,2,3,4,5],
# [6,7,8,9,10],
# [11,12,13,14,15],
# ]
# total = 0 
# for num in numbers:
#     total+= num[0] + num[-1]

# print(total)



num = int(input("Enter number of times:"))
x = 1
even_num = []
odd_num = []
while x <= num:
    n = int(input("Enter number:"))
    if n%2 == 0:
        even_num.append(n)
    else:
        odd_num.append(n)
    x +=1
print(f"Even numbers: {even_num}")
print(f"Odd Numbers: {odd_num}")