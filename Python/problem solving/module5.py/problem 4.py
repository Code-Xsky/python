# Write a program to find the maximum of 3 numbers

def maximum(val1, val2, val3):
    if val1 > val2 and val1 > val3:
        print("It's a greater", val1)
    elif val2 > val1 and val2 > val3:
        print("It's a greater", val2)
    else:
        print("It's a greater", val3)
maximum(2, 5, 9)

# Write a python function to create and print a list where the values are square of number between 1 and 30

def createList():
    l = []
    for i in range(1, 31):
        l.append(i**2)
    return l
print(createList())

# Write a python function that takes a number as a parameter and check if the number is prime or not 

def checkPrime(num):
    if num <= 1:
        print("It's not a prime number")
    else:
        for i in range(2, num):
            if num% i == 0:
                print("It's not a prime number")
                break;
            else:
                print("It's a prime number")
                break;
print(checkPrime(14))


# Write a python function to sum all numbers in a list

def addNumbers(numbers):
    total = 0
    for i in numbers:
        total = total+i
    return total
print(addNumbers([10, 20, 30]))

# Write a python program to solve the fibonacci sequence using recursion

def fibonacci(numb):
    if numb == 1:
        return 0
    elif numb == 2:
        return 1
    else:
        return (fibonacci(numb - 1) + fibonacci(numb - 2))
print(fibonacci(7))




















