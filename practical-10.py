#10.
def factorial(n):
    if n == 0 or n ==1:
        return 1
    else:
        return n*factorial(n-1)

num = int(input("enter number:"))
result = factorial(num)
print(num,"factorial is",result)
