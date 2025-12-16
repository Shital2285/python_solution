

1. Program adds two numbers provided by the user

Code
a=int(input("Enter The Number 1:"))
b=int(input("Enter The Number 2:"))
c=a+b
print(c)

Output
 











2. Program to calculate area of triangle.

Code

a=float(input("Enter the value of side a:"))
b=float(input("Enter the value of side b:"))
c=float(input("Enter the value  of side c:"))
s=(a+b+c)/2
area=(s*(s-a)*(s-b)*(s-c))**0.5
print("area of triangle",area)

Output

 






3. Program to find out average of three numbers.

Code:
a=int(input("Enter The Number 1:"))
b=int(input("Enter The Number 2:"))
c=int(input("Enter The Number 2:"))
sum=a+b+c
average=sum/3
print("Average Of Three Number",average)

Output

 












4. Program to find out sum of ten no.
Code

sum=0
for i in range(1,11):
    sum+=i
    print(sum)


Output

 








5. Program to find out square root of no.

Code
import math
a=int(input("Enter The Number"))
print(math.sqrt(a))


Output

 









6. Program to find out square of no.
Code
a=int(input("Enter The Number"))
square=a*a
print(square)


Output


 









Experiment No 2


1.Program to check if the input number is ood or even

num=int(input("Enter The Number:"))
if(num%2==0):
    print("Number Is Even")
else:
   print("Number Is Odd")


 







2.program check if the number is positive  and display appropriate message

num=int(input("Enter The Number"))
if(num>=0):
    if(num==0):
        print("The Number Is Provided Zero")
    else:
        print("The Number Is Positive")
else:
    print("The Number Is Negative")


 






3. program for check the number provided by user is an armstrog number or not armstrong

num = int(input("Enter number : "))
sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit * digit * digit
    temp = temp//10
 if sum==num:
    print('It is an Armstrong number')
else:
    print('It is not an Armstrong number')	






4.program check the  if a string is palindrom or not

string=input(("Enter a letter:"))  
if(string==string[::-1]):  
      print("The letter is a palindrome")  
else:  
      print("The letter is not a palindrome")	



 









5.program to find the factorial number is provided by user
num = int(input("Enter a number: "))    
factorial = 1    
if num < 0:    
   print(" Factorial does not exist for negative numbers")    
elif num == 0:    
   print("The factorial of 0 is 1")    
else:    
   for i in range(1,num + 1):    
       factorial = factorial*i    
   print("The factorial of",num,"is",factorial) 


 








Practical 3
1. Program to add two matrices using nested loop
X = [[12,7,3],
    [4 ,5,6],
    [7 ,8,9]]
Y = [[5,8,1],
    [6,7,3],
    [4,5,9]]
result = [[0,0,0],
         [0,0,0],
         [0,0,0]]
# iterate through rows
for i in range(len(X)):
   # iterate through columns
   for j in range(len(X[0])):
       result[i][j] = X[i][j] + Y[i][j]
for r in result:
 print(r)   

 

2. Program to multiply two matrices using nested loops
X = [[12,7,3],
    [4 ,5,6],
    [7 ,8,9]]
Y = [[5,8,1,2],
    [6,7,3,0],
    [4,5,9,1]]
result = [[0,0,0,0],
         [0,0,0,0],
         [0,0,0,0]]
for i in range(len(X)):
   for j in range(len(Y[0])):
       for k in range(len(Y)):
           result[i][j] += X[i][k] * Y[k][j]
for r in result:
   print(r) 


 
3. transpose of a matrix
N = 4
def transpose(A, B):
    for i in range(N):
        for j in range(N):
            B[i][j] = A[j][i]
if __name__ == '__main__':
  A = [[1, 1, 1, 1],
       [2, 2, 2, 2],
       [3, 3, 3, 3],
       [4, 4, 4, 4]]

  B = [[0 for x in range(N)] for y in range(N)]
  transpose(A, B)
  print("Result matrix is")
  for i in range(N):
      for j in range(N):
          print(B[i][j], " ", end='')
      print()

 
4. #Program to count the number of each vowels

vowels = 'aeiou'
ip_str = 'Welcome to SKn college of Engg Pandharpur'
ip_str = ip_str.casefold()
count = {}.fromkeys(vowels,0)
for char in ip_str:
   if char in count:
       count[char] += 1

my_str = "Hello this Is an Example With cased letters"
words = [word.lower() for word in my_str.split()]
words.sort()
print("The sorted words are:")
for word in words:
   print(word)
