# # num=int(input("enter the number"))
# # sum=0
# # temp=num
# # while temp>0:
# #     digit=temp%10
# #     sum+=digit**3
# #     temp//=10
# # if sum==num:
# #     print("no is armstrong")
# # else:
# #     print("number is not armstrong")        


# # string=input("enter the string")
# # if(string==string[::-1]):
# #     print("string is   plaindrome")
# # else:
# #     print("string is not palindrome")


# # num=int(input("enter the number"))
# # if num>1:
# #     for i in range(2,int(num/2)+1):
# #         if(num%i)==0:
# #             print(num,"element is prime")
# #             break
# #         else:
# #             print(num,"elememt is not prime")    
# # l1=[1,2,3,4,5,6,7,89,86,1,23,4,5,6,4,5,6] 
# # print(l1)
# # print(l1[:5])
# # print(l1[5:])
# # l1.remove(86)
# # print("after removing",l1)
# # l1.append(100)
# # print("after inserting",l1)
# # print(list(set(l1)))
# # print("after the removing duplicate element",l1)
# # l2=[]
# # l2=l1.copy()
# # print(l1)

# # a={1,2,3,4,5}
# # b={5,6,7,8,9}
# # print("union",a|b)
# # print("intesection",a&b)
# # print("difference",a-b)
# # print("symmetry diffrence",a^b)

# # string="helloWorld"
# # print(string[0:6])
# # print(string[::-1])
# # print("after reversing",string[::-1])
# # print(string.upper())
# # print(string.lower())
# # string1="welcome"
# # string2="skncoe"
# # string3=string1+""+string2
# # print(string3)
# # print(string*3)



# # from threading import Thread
# # import time
# # class A(Thread):
# #     def run(self):
# #         for i in range(1,5):

# #           print("hello")
# #           time.sleep(1)
# # class B(Thread):
# #     def run(self):
# #         for i in range(1,5):

# #           print("world")
# #           time.sleep(1)          
# # a1=A()
# # b1=B()
# # a1.start()
# # b1.start()      

# def devide_number(a,b):
#     try:
#         result=a/b
#     except ZeroDivisionError:
#         print("devsion by zero is not allowed")
#     else:
#         print("result:",result)
#     finally:
#         print("execution finished")          
# devide_number(10,2)          
# # devide_number(10,0)

# class cake:
#     def__init__(self):

#      self.make="cake"
#      self.flavour="cholecte"
#     selt.test="good"
# cake=cake()
# print(cake.make)
# print(cake.flavoue)
# print(cake.test)



# # import pymysql
# # def get_db_info():
# #     try:
# #      db.conn=pymysql.connect(host="localhost",user="root",password="root123",database=name)
# #      return db.conn
# #     except ConnectionError:
# #      print("db not found")  
# # def get_Info():
# #     conn=get_db_info("college")
# #     query="select*from stud"
# #     comm_channel=conn.cursor()
# #     comm_channel.execute.query()
# #     result=comm_channel.fetchall()
# #     print(result)
# # get_Info()    

#  Python program to demonstrate
# # single inheritance
 
# # Base class
# class Parent:
#     def func1(self):
#         print("This function is in parent class.")
 
# # Derived class
 
 
# class Child(Parent):
#     def func2(self):
#         print("This function is in child class.")
 
 
# # Driver's code
# object = Child()
# object.func1()
# object.func2()





# Python program to demonstrate
# # multiple inheritance
 
# # Base class1
# class Mother:
#     mothername = ""
 
#     def mother(self):
#         print(self.mothername)
 
# # Base class2
 
 
# class Father:
#     fathername = ""
 
#     def father(self):
#         print(self.fathername)
 
# # Derived class
 
 
# class Son(Mother, Father):
#     def parents(self):
#         print("Father :", self.fathername)
#         print("Mother :", self.mothername)
 
 
# # Driver's code
# s1 = Son()
# s1.fathername = "RAM"
# s1.mothername = "SITA"
# s1.parents()





# # Python program to demonstrate
# # Hierarchical inheritance


# # Base class
# class Parent:
# 	def func1(self):
# 		print("This function is in parent class.")

# # Derived class1


# class Child1(Parent):
# 	def func2(self):
# 		print("This function is in child 1.")

# # Derivied class2


# class Child2(Parent):
# 	def func3(self):
# 		print("This function is in child 2.")


# # Driver's code
# object1 = Child1()
# object2 = Child2()
# object1.func1()
# object1.func2()
# object2.func1()
# object2.func3()




# # Python program to demonstrate
# # hybrid inheritance


# class School:
# 	def func1(self):
# 		print("This function is in school.")


# class Student1(School):
# 	def func2(self):
# 		print("This function is in student 1. ")


# class Student2(School):
# 	def func3(self):
# 		print("This function is in student 2.")


# class Student3(Student1, School):
# 	def func4(self):
# 		print("This function is in student 3.")


# # Driver's code
# object = Student3()
# object.func1()
# object.func2()




# multilevel


# class Animal:  
#     def speak(self):  
#         print("Animal Speaking")  
# #The child class Dog inherits the base class Animal  
# class Dog(Animal):  
#     def bark(self):  
#         print("dog barking")  
# #The child class Dogchild inherits another child class Dog  
# class DogChild(Dog):  
#     def eat(self):  
#         print("Eating bread...")  
# d = DogChild()  
# d.bark()  
# d.speak()  
# d.eat()  




# t=(1,2,3,4)
# t1=('a','b','c')
# print(t1[1:2])
# t3=t+t1
# print(t3)
# del t1



    # try:
    #     num1=int(input("enter the number"))
    #     num2=int(input("enter the number"))
    #     result=num1/num2
    # except ZeroDivisionError:
    #     print("not devided")
    # except ValueError:
    #     print("invalid input")
    # else:
    #     print("result",result)        
    # finally:
    #     print("completed")



# import numpy as np  
# a1=np.array([1,2,3,4])
# a2=np.array([5,6,7,8])
# addition=a1+a2
# print("Addition",addition)


# def devide_number(a,b):
#     try:
#         result=a/b
#     except ZeroDivisionError:
#         print("number cannot devided by zero")
#     else:
#         print("result is:",result)   
#     finally:
#         print("complete solution")         
# devide_number(10,2)        
# devide_number(10,0)


# import pymysql
# def get_db_info(name):
#     try:
#         db_conn=pymysql.connect(host="localhost",user="root",password="root123",database=name)
#         return db_conn
#     except ConnectionError:
#         print("DB not found")
# def get_Info():
#     conn=get_db_info("college")
#     query="select * from stud"
#     comm_channel=conn.cursor()
#     comm_channel.execute(query)
#     result=comm_channel.fetchall()
#     print(result)
# # get_Info()   
# class student:

#      def __init__(self,name):
#       self.name=Name
#       self.rollno=rollno
#       self.marks=marks
#     def write self:
#         print("hello i am",self.name)
#         print("my roll no",self.rollno)
#         print("my marks are",self.marks)
#      s1=student("a",1,90)
#     s2=student("b",2,90)      

# s1.write()
# s2.write()

# class Student:

#     def __init__(self, name, rollno, marks):  # Fixed double underscores for __init__
#         self.name = name  # Corrected capitalization (Name -> name)
#         self.rollno = rollno
#         self.marks = marks

#     def write(self):  # Added parentheses after "write"
#         print("Hello, I am", self.name)
#         print("My roll number is", self.rollno)
#         print("My marks are", self.marks)


# # Creating instances of the Student class
# s1 = Student("a", 1, 90)  # Fixed class name capitalization
# s2 = Student("b", 2, 90)

# # Calling the write method for each instance
# s1.write()
# s2.write()

d={1:"a",2:"b"}
print(dir(dict))
d2=d.copy()
print("d1 is",d2)
d1=dict.fromkeys(d)
print(d2)

d1=d.items()
print(d1)
print("keys",d.keys)
print("values",d.values)
d.popitem()
print(d)
d.update({3:"c"})
print(d)
print( "length",len(d))