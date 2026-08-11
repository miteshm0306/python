#8. Write a program to explain mutable and immutable objects in Python.

#mutable
print("mutable ")
list1 = [1, 2, 3] 
print("List:", list1, )
list1.append(4) 
print("List:",list1) 

print("set mutable")
set1 = {10,20,30}
print("set",set1)
set1.add(40)
print("updated set",set1)

print("dict mutable")
dict1 = {"name":"mitesh" , "course":"msc it"}
print("dictionary",dict1)
dict1["course"]="mca"
print(dict1)

print("immutable")   
my_tuple = (1, 2) 
print("Tuple:", my_tuple)
my_tuple.append(2)
print(my_tuple)



  
