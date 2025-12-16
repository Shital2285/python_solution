L1=[1,2,3,4,5,6,7,7,6,5,4,3,2,1]
print(list(set(L1)))

# num=int(input("enter the number"))
# sum=0
# temp=num
# while temp>0:
#     digit=temp%10
#     sum+=digit**3
#     temp//=10
# if sum==num:
#     print("number is armstrong")
# else:
#     print("number is not armstrong")    


num=int(input("enter the number"))
if num>1:
    for i in range(2,int(num/2)+1):
        if(num%i)==0:
            print(num,"is a not prime number")
            break
        else:
            print(num,"is a prime number")



# string=input("enter the number")
# if(string==string[::-1]):
#     print("string is palindrome")
# else:
#     print("string is not palindrome")

# l1=[1,2,3,4,5,6,7,2,1,4,3,5,6,1,2,3,5,6,7,6,100]
# print[l1]
# print(len(l1))
# print(l1[1:5])
# print(l1[:5])
# print(l1[5:])
# l1.remove(100)
# print("after the removing",l1)
# l1.append(200)
# print("after the adding",l1)
# print(list(set(l1)))
# l2=[]
# l2=l1.copy()
# print(l2)


file=open("E:\python\python12\shital.txt","w")
list=[]
for i in range(3):
    name=input("enter the number")

    list.append(name+'\n')

    print("data is written") 



# print(file.read())
# print(file.writable())
# print(file.readable())


# file=open("E:\python\python12\shital.txt","w")
# # print(file.writable())
# print(file.write("""hfbgjhdrgdfjkgnbnfjbgiudfhgkjfddddddkjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjghfdgur
#                   fhuhgffjghfudghfdkghdfd
#                   dfghkdjfhgghdjgfhdgfughirug
#                   gjnfdjkghdutgh
#                   fgjdhud
#                   bjdfhgi
#                   bnjdfhgiordhu
#                   bjdfghodtiuho
#                   bjdfghdiothuepi
#                   gjfdhgfduogh
#                   gjfhgurgh9r
#                   fgjbkdrhtrowi
#                   jgdthgyieo5ur
#                   fmnguertyow
#                   gbdhgirtyoifndjbhsjf
#                   rrhughy8rgujfgndsjfbdshfgw9tw8y
#                   rekjtoirug0e9r"""))




