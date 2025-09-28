# Write a Program to check if a number is prime or not

num = int(input("Enter any number to check it's prime or not: "))

if num <= 1:
    print("It's not a prime number")
    
else:
    for i in range(2, num):
        if num% i == 0:
            print("It's not a prime number")
        else:
            print("It's a prime number")
            break;
