num=12
if num>1:
    for i in range (2,int(num/2)+1):
        if(num%i)==0:
            print(num,"is a not prime number")
            break
        else:
            print(num,"is an prime number")
