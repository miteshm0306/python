list1 = [1, 2, 3, 4, 5]

sq_list = [x * x for x in list1]
print("list comprehension:", sq_list)

sq_dict = {x: x * x for x in list1}
print("dictionary comprehension:", sq_dict)

num_list = [10, 20, 20, 30, 40, 40]
unique_set = {x for x in num_list}
print("set comprehension:", unique_set)
