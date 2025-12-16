a=[1,15,17,23,55,98]
g=a[0]
print("i+a")
for i in a:
    print(i,a)
    if i>g:
        print(i,g)
        g=i
        print(g)
