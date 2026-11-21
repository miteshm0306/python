marks = int(input("enter your marks:"))

if marks >= 35:
    print("you are pass")

if marks >= 50:
    print("good score")
else:
    print("need improvement")

if marks >= 80:
    print("grade A")
elif marks >= 60:
    print("grade B")
elif marks >= 35:
    print("grade C")
else:
    print("fail")
