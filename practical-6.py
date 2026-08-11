#6. Write a program to illustrate the use of tuples and sets with basic operations

tuple1 = (10,20,30,40)
print(tuple1)

tuple2 = ("mca","mscit","cuber security")
print(tuple2)

tuple3=()
print(tuple3)
print(tuple1[0])
print(tuple1[0:2])

tuple3 = tuple1 + tuple2
print(tuple3)

del tuple3

print("length:" , len((tuple1)))
print("repetetion" , tuple2 * 4)
print("membarship",30 in (tuple1))
for x in (tuple1) :
    print (x, end = ' ')

