list1=["mca","msc","cyber security"]

ilist=iter(list1)
print(next(ilist))
print(next(ilist))
print(next(ilist))

dict = {'name':'mitesh',
        'age':21,
        'course':'mca'
    }

iter_dict=iter(dict)

print('dictionary',next(iter_dict))
print('dictionary',next(iter_dict))
print('dictionary',next(iter_dict))
