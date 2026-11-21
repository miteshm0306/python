def func(num):
    count = 0
    for  i in range(num):
        count += i
        if  i >=5:
            yield i
        
gen=func(11)

print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
