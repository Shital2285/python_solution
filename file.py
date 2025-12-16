

# file=open("E:\wxyz.txt","w")
# print(file.writable())
# print(file.read())
# print(file.write("welcome to cse department"))

# file=open("E:\wxyz.txt","a")

# print(file.read())
# print(file.write(" cse department"))



# x=lambda a,b:a+b
# print(x(2,3,))
# x=lambda a,b:a-b
# print(x(2,3))
# x=lambda a,b:a*b
# print(x(2,26))
# # x=lambda a,b:a/b
# # # print(x(2,8))
# file=open("E:\python\python12\shb.txt","w")
# print("namezz")
# file.append(name+'\n')

# # print(file.writable())
# #print(file.read())
# # print(file.readlines(2))
# print(file.writelines("""jfnhfbhebhnhfjuerhgvbhfbvjjjjvjfdbvieughvfvn
# gcgvhvbvgvckh
# vgvcgfhtfhj

# vcghchgljkbjk
# mbvgcfdighj
# ftydtyfityfvb 
# vcfxffcvfcfrdyu
# fdcghfkuhm"""))
 
# file1 = open("E:\python\python12\shb.txt", "w") 
# lst = [] 
# for i in range(3): 
#     name = input("Enter the name of the employee: ") 
#     lst.append(name + '\n') 
    
# file1.writelines(lst) 
# file1.close() 
# print("Data is written into the file.")/
from threading import Thread
import time
class a(Thread):
    def run (self):
        for i in range(1,6):
            print ("hello")
            time.sleep(1)
class b(Thread):
    def run (self):
        for i in range(1,6):
            print ("welcome")
            time.sleep(1)

a1=a()
b1=b()
a1.start()
b1.start()            




