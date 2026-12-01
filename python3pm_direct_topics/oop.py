# what is oop?
# oop is a programming paradigm based on the concept of "objects", 
#which can contain data, 
#in the form of fields (often known as attributes or properties),
# and code, in the form of procedures (often known as methods).

# what is class?
# A class is a blueprint for the object.

# what is object?
# An object is an instance of a class.

# what is method?
# A method is a function that is associated with an object.

# what is attribute?
# An attribute is a variable that is associated with an object.

# what is self?
# self represents the instance of the class.

# class Introduction:
#     x=10 

#     def info(self):
#         print("hello world")
    
#     def add(self,a,b):
#         print(a+b)

# # instance of class
# obj = Introduction()
# print(obj.x)
# obj.info()
# obj.add(10,20)

# what is constructor?
# A constructor is a special type of method (function) 
# which is used to initialize the instance members of the class.

# class Introduction:
#     # @staticmethod
#     # @classmethod
#     # @property
#     # setter and getter
#     # scope of variable
#     def new(self,*args,**kwargs):
#         print("hello new")
#         return super().new(self,*args,**kwargs)

#     def init(self):
#         print("hello constructor")

#     def info(self):
#         print("hello world")

#     def str(self):
#         return "hello str"


#     def del(self):
#         print("hello destructor")

    
# obj =Introduction()
# obj.info()


# import sqlite3
# class Database:
#     def init(self):
#         self.conn = sqlite3.connect('oop\college.sqlite3')
#         self.cr = self.conn.cursor()
#         self.table()

#     def table(self):
#         self.cr.execute("""
#                            CREATE TABLE IF NOT EXISTS students(
#                            id INTEGER PRIMARY KEY AUTOINCREMENT,
#                            name TEXT NOT NULL,email TEXT NOT NULL,
#                            address INTEGER NOT NULL)""")
#         self.conn.commit()


#     def insert(self,name,email,address):
#         self.cr.execute("""
#         INSERT INTO students(name,email,address) VALUES(?,?,?)
#         """, (name,email,address))
#         self.conn.commit()
#         print("Data inserted successfully")

#     def show(self):
#         self.cr.execute("""SELECT * FROM students""")
#         data = self.cr.fetchall()
#         for i in data:
#             print(i)

#     def update(self,id,name,address):
#         self.cr.execute(""" UPDATE students SET name = ?,
#                         address = ? WHERE id = ?""",(name,address,id))
#         self.conn.commit()
#         print("Data updated successfully")


#     def delete(self,id):
#         self.cr.execute(""" DELETE FROM students WHERE id = ?""",(id,))
#         self.conn.commit()
#         print("Data deleted successfully")
        

# obj = Database()
# # obj.show()
# # obj.insert("sita","sita@gmail.com","Delhi")
# obj.update(3,"rama","kathmandu")
# # obj.delete(2)


# import sqlite3
# class Database:
#     def init(self):
#         self.conn = sqlite3.connect('college.sqlite3')
#         self.cr = self.conn.cursor()
#         self.table()

#     def table(self):
#         self.cr.execute("""
#                            CREATE TABLE IF NOT EXISTS students(
#                            id INTEGER PRIMARY KEY AUTOINCREMENT,
#                            name TEXT NOT NULL,email TEXT NOT NULL,
#                            address INTEGER NOT NULL)""")
#         self.conn.commit()


#     def insert(self,name,email,address):
#         self.cr.execute("""
#         INSERT INTO students(name,email,address) VALUES(?,?,?)
#         """, (name,email,address))
#         self.conn.commit()
#         print("Data inserted successfully")

# obj = Database()
# obj.insert("Rahul","rahul@gmail.com","Delhi")