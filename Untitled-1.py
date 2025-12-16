# from threading import Thread
# import time

# class A(Thread):
#     def run(self):
#         for i in range(1,5):
#             print("hello")
#             time.sleep(1)

# class B(Thread):
#     def run(self):
#         for i in range(1,5):
#             print("world")
#             time.sleep(1)
# a1=A()
# b1=B()
# a1.start()
# b1.start()            

# class parent:
#     def fun1(self):
#         print("this is parent class")
# class child(parent) :
#     def fun2(self):
#         print("this is child class")       
# object=child()
# object.fun1()
# object.fun2()        

# class mother:
#     mothername=""
#     def fun1(self):
#         print(self.mothername)
# class father:
#     fathername=""
#     def fun2(self):
#         print(self.fathername)

# class son(mother,father):
#     def fun3(self):
#         print("mother name is",self.mothername)
#         print("father name is",self.fathername)


# s=son()
# s.mothername="riya"   
# s.fathername="karan"     
# s.fun3()

# class parent:
#     def fun1(self):
#         print("this is parent class")
# class child1(parent):
#     def fun2(self):
#         print("this is child 1class")  
# class child2(parent):
#     def fun3(self):
#         print("this is child2 class")               
# object=child1()
# # object=child2()
# object.fun1()
# object.fun2()
# object=child2()
# object.fun1()
# object.fun3()
A = {0, 2, 4, 6, 8}; 
B = {1, 2, 3, 4, 5}; 
  
# union 
print("Union :", A | B) 
  
# intersection 
print("Intersection :", A & B) 
  
# difference 
print("Difference :", A - B) 
  
# symmetric difference 
print("Symmetric difference :", A ^ B) 
    