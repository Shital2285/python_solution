currbal=1000
def dep():
   print("enter amount to be deposit")
   atmdep=int(input())
   currbal=currbal+atmdep
           print("current avi bal is",currbal)
           print("1.deposit 2.withdraw 3.logs 4.exit")
             print("enter choice")
             a=int(input())
  if a==1:
           dep()
