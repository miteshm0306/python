#7. Write a program to create a dictionary and demonstrate dictionary methods and iteration
dict= {
    "name":"mitesh",
    "rollno":110,
    "course":"mscit"
    }
dict1 = {
     "name":"sidh",
    "rollno":108,
    "course":"mca"
    }
print(dict)

dict['course'] = "mca"
print("updated dict.:",dict)

dict['college'] = "marwadi"
print("added new entry:",dict)

print(len(dict))

print ("Variable Type :",type (dict))

dict1=dict.copy()
print(dict1)

del dict1['name']
print(dict1)

dict1.clear()
print(dict1)

del dict1
#print(dict1)



