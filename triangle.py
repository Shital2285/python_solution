#formula to calculate the area of triangle
#A=a+b+c/2
a=float(input("Enter the value of side a:"))
b=float(input("Enter the value of side b:"))
c=float(input("Enter the value  of side c:"))
s=(a+b+c)/2
area=(s*(s-a)*(s-b)*(s-c))**0.5
print("area of triangle",area)