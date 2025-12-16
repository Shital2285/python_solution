
# def divide_numbers(num1, num2):
#     try:
#         result = num1 / num2
#         print(f"The result of {num1} divided by {num2} is {result}.")
#     except ZeroDivisionError:
#         print("Error: You cannot divide by zero. Please provide a non-zero denominator.")
# num1 = float(input("Enter the numerator: "))
# num2 = float(input("Enter the denominator: "))
# divide_numbers(num1, num2)

 
# def read_file(file_path):
#     try:
#         with open(file_path, 'r') as file:
#             content = file.read()
#             print("File content:")
#             print(content)
#     except FileNotFoundError:
#         print(f"Error: The file '{file_path}' was not found.")
#     except IOError:
#         print(f"Error: An IOError occurred while trying to read the file '{file_path}'.")
#     except Exception as e:
#         print(f"An unexpected error occurred: {e}")
# file_path = input("Enter the path to the file you want to read: ")
# read_file(file_path)



# import random
# print("Hi welcome to the game, This is a number guessing game.\nYou got 7 chances to guess the number. Let's start the game")
# number_to_guess = random.randrange(100)
# chances = 7
# guess_counter = 0
# while guess_counter < chances:
#     guess_counter += 1
#     my_guess = int(input('Please Enter your Guess : '))
#     if my_guess == number_to_guess:
#         print(f'The number is {number_to_guess} and you found it right !! in the {guess_counter} attempt')
#         break
#     elif guess_counter >= chances and my_guess != number_to_guess:
#         print(f'Oops sorry, The number is {number_to_guess} better luck next time')
#     elif my_guess > number_to_guess:
#         print('Your guess is higher ')
#     elif my_guess < number_to_guess:
#         print('Your guess is lesser')

# class Triangle:
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height
#     def area(self):
#         return 0.5 * self.base * self.height
# if __name__ == "__main__":
#     base = float(input("Enter the base of the triangle: "))
#     height = float(input("Enter the height of the triangle: "))
#     triangle = Triangle(base, height)
#     area = triangle.area()
#     print(f"The area of the triangle is: {area}")

# class Shape:
#     def __init__(self):
#         pass
#     def area(self):
#         raise NotImplementedError("This method should be overridden by subclasses")
# class Triangle(Shape):
#     def __init__(self, base, height):
#         super().__init__() 
#         self.base = base
#         self.height = height
#     def area(self):
#         return 0.5 * self.base * self.height
# if __name__ == "__main__":
#     base = float(input("Enter the base of the triangle: "))
#     height = float(input("Enter the height of the triangle: "))    
#     triangle = Triangle(base, height)
#     area = triangle.area()
#     print(f"The area of the triangle is: {area}")


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def display_person_info(self):
#         print(f"Name: {self.name}")
#         print(f"Age: {self.age}")
# class Academic:
#     def __init__(self, student_id, major):
#         self.student_id = student_id
#         self.major = major
#     def display_academic_info(self):
#         print(f"Student ID: {self.student_id}")
#         print(f"Major: {self.major}")
# class Student(Person, Academic):
#     def __init__(self, name, age, student_id, major):
#         Person.__init__(self, name, age)  
#         Academic.__init__(self, student_id, major)  
#     def display_student_info(self):
#         print("Student Information:")
#         self.display_person_info()
#         self.display_academic_info()
# if __name__ == "__main__":
#     name = input("Enter the student's name: ")
#     age = int(input("Enter the student's age: "))
#     student_id = input("Enter the student ID: ")
#     major = input("Enter the student's major: ")
#     student = Student(name, age, student_id, major)
    # student.display_student_info()
 
# def __init__(self, name, age):
#         self.name = name
#         self.age = age
# def display_person_info(self):
#     print(f"Name: {self.name}")
#     print(f"Age: {self.age}")
# class Customer(Person):
#     def __init__(self, name, age, customer_id):
#         super().__init__(name, age)  
#         self.customer_id = customer_id
#     def display_customer_info(self):
#         print("Customer Information:")
#         self.display_person_info()  
#         print(f"Customer ID: {self.customer_id}")
# class PremiumCustomer(Customer):
#     def __init__(self, name, age, customer_id, membership_level):
#         super().__init__(name, age, customer_id)  
#         self.membership_level = membership_level
#     def display_premium_info(self):
#         print("Premium Customer Information:")
#         self.display_customer_info()  # Display customer info
#         print(f"Membership Level: {self.membership_level}")
# if __name__ == "__main__": 
#     name = input("Enter the customer's name: ")
#     age = int(input("Enter the customer's age: "))
#     customer_id = input("Enter the customer ID: ")
#     membership_level = input("Enter the membership level: ")
#     premium_customer = PremiumCustomer(name, age, customer_id, membership_level)
#     premium_customer.display_premium_info()

 
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def display_person_info(self):
#         print(f"Name: {self.name}")
#         print(f"Age: {self.age}")
# class Customer(Person):
#     def __init__(self, name, age, customer_id):
#         super().__init__(name, age)  
#         self.customer_id = customer_id
#     def display_customer_info(self):
#         print("Customer Information:")
#         self.display_person_info()  
#         print(f"Customer ID: {self.customer_id}")
# class PremiumCustomer(Customer):
#     def __init__(self, name, age, customer_id, membership_level):
#         super().__init__(name, age, customer_id)  
#         self.membership_level = membership_level
#     def display_premium_info(self):
#         print("Premium Customer Information:")
#         self.display_customer_info()  # Display customer info
#         print(f"Membership Level: {self.membership_level}")
# if __name__ == "__main__": 
#     name = input("Enter the customer's name: ")
#     age = int(input("Enter the customer's age: "))
#     customer_id = input("Enter the customer ID: ")
#     membership_level = input("Enter the membership level: ")
#     premium_customer = PremiumCustomer(name, age, customer_id, membership_level)
#     premium_customer.display_premium_info()

1. Create a database which contains student's  information.
import pymysql
def Get_db_info(name):
    try:
         db_conn=pymysql.connect(host="localhost",user="root",password="root123"
            ,database="stud")
        return db_conn
    except ConnectionError:
        print("Database not found")
def get_info():
    conn=Get_db_info("stud") 
    query="select * from Stud_info"
    comm_channel=conn.cursor()
    comm_channel.execute(query)
    result=comm_channel.fetchall()
    print(result)

 
