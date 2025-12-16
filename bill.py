unit=250
a=unit
total=0
if a<=100 and a>=100:
    unit=unit-100
    total=unit*3
elif a<=200 and a>=200:
    unit=unit-200
    total=total+unit1*6
elif a<=300:
    total= total+unit*9
else:
    print("Not available")
print(total)


employees={}
for i in range(3):
    name=input("enter employee name:")
    salary=input("enter employee salary")
    employees[name]=salary
    print(employees)

