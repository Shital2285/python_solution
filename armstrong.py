
program for check the number provided by user is an armstrog number or not armstrong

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