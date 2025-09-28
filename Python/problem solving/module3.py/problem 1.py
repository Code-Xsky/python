# Write a Program to get Fibonacci series up to 10 numbers

a = 0
b = 1

for i in range(2, 11):
    c = a + b
    a = b
    b = c
    print(c)


a = 0
b = 1

n = int(input("Enter number: "))

if n == 1:
    print("1")
else :
    for i in range(2, n):
        c = a + b
        b = c
        a = b
        print(c)







