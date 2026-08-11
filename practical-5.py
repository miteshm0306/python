#5. write a program to create and manipulate lists using indexing slicing and list comprehensions.
list1 = [10,20,30]
list2 = [80,90,100]

print( "index:" ,list1.index(20))
print("concatination:",list1 + [40,50,60])
print("repetation:",list2 * 2)
print("Membership:",20 in list1)

print("minimum:",min(list1))
print("maximum:",max(list1))
blank = list()
print("emptylist:",blank)
list1.append(70)
print("append:",list1)
print("count",list1.count(10))
list1.extend(list2)
print("extend:",list1)
print("lenght:", len(list1))
list1.insert(0,0)
print("insert:",list1)
print("pop:",list1.pop(0))
list1.remove(100)
print("remove:",list1)
list1.reverse()
print("reverse:",list1)
list1.sort()
print("sorting",list1)
