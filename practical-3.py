#3 write a program to perform arithmatic relation and logical operations using python operators
operation= int(input("""*****Select Arithmatic Operation*****
        enter 1 for addition
        enter 2 for substraction
        enter 3 for mulstiplication
        enter 4 for devision
        """))

num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))

if(operation==1):
    print("sum is:",num1+num2)
elif(operation==2):
    print("substraction is:",num1-num2)
elif(operation==3 and num2 != 0):
        print("multiplication is:",num1*num2)
elif(operation==4):
    print("devision is:",num1/num2)
else:
    print("please select valid value")
    


