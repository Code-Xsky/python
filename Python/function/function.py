#  Normal fumction
def R():
    print("Rumi")
R()

# Parameters and arguments
def hello(x, y):
    print(x + y)
hello(10, 20)


# Rbitary Arguments
def Rbitary(*name):
    print("My name is: ",name[0])
Rbitary("Shantanu", "Rumi")

#  Return statement

def add(x, y):
    return x + y
print(add(10, 20))

# Write a program to calculate factorial of any number by using function

def fact(x):
    if x == 1:
        return 1
    else:
        return x*fact(x-1)
print(fact(5))

