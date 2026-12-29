# Week 1 - Python Loops

print("Numbers from 1 to 10")

for i in range(1, 11):
    print(i)

print("Multiplication Table")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)