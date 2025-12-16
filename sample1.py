# Python3 code to demonstrate working of
# Tuple multiplication

# initialize tuples
test_tup1 = (10, 4, 5, 6)
test_tup2 = (5, 6, 7, 5)

# printing original tuples
print("The original tuple 1 : " + str(test_tup1))
print("The original tuple 2 : " + str(test_tup2))

# Tuple multiplication
res=[]
for i in range(0,len(test_tup1)):
	res.append(test_tup1[i]*test_tup2[i])
res=tuple(res)

# printing result
print("The multiplied tuple : " + str(res))
