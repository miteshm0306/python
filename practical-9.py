#9. Write a program to define and use user-defined functions with different types of arguments.
print("addition")
def add(a, b):
    print("Result:", a + b)

add(10, 20)

print("default arguments")
def greet(name,message="hello"):
    print(message,name)
greet("mitesh")
greet("sidh")

print("keyword argument")
def student(name,age):
    print("name",name,  "age",age)

student(age=20,name="mitesh")


print("variable_lenght argument  *args")
def total(*number):
    print("parameter:",number)
    print("sum:",sum(number))
total(10,20,30,40)
