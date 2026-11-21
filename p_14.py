num = int(input("Enter a number: "))
sum1 = 0

while num > 0:
    digit = num % 10
    sum1 += digit
    num = num // 10

print("Sum :", sum1)
