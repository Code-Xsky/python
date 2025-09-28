# Write a program to calculate factorial of any number by using function

def fact(x):
    if x == 1:
        return 1
    else:
        return x*fact(x-1)
print(fact(5))
print(fact(10))

