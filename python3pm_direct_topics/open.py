# function
# open


# handel = open('data.txt','w')
# handel.write('Hello Python')
# handel.close()

# handel = open('data.txt','a')
# handel.write('Hello Python\n')
# handel.close()

# obj = open('data.txt','r')
# print(obj.read())



# obj = open('users.txt','a')
# name = input('Enter your name:')
# email = input('Enter your email:')
# address = input('Enter your address:')
# obj.write(name)
# obj.write("\n")
# obj.write(email)
# obj.write("\n")
# obj.write(address)
# obj.write("\n")
# obj.close()



name = input('Enter your name:')
grade = input('Enter your class')
nep = int(input('Enter your nepali marks:'))
eng = int(input('Enter your english marks:'))
math = int(input('Enter your math marks:'))
sci = int(input('Enter your ma marks:'))
soc = int(input('Enter your social marks:'))
total = nep+eng+math+sci+soc
percentage = total/5
division=''
if percentage >= 80:
    division='Distinction'
elif percentage >= 60:
    division='First'
elif percentage >= 45:
    division = 'Second'
else:
    division = 'Third'
obj = open('result.txt','a')
obj.write("Total:"+ str(total))
obj.write("\n")
obj.write("Percentage:"+ str(percentage))
obj.write("\n")
obj.write("Division:"+ str(division))
obj.write("\n")
obj.close()