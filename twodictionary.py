a={"a":1,"b":2,"c":3,"d":4}
b={"c":3,"d":4,"e":5,"f":6}
res= a.items()and b.items()
for i in sorted(res):
    print(i[0],end="")
