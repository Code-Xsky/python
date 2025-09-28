# Write a Program to find a palindrome of integers

num = int(input("Enter any number to check it's plaindrome or not: "))
temp = num
rev = 0

while num > 0:
    dig = num % 10
    rev = rev * 10 + dig
    num = num // 10

if rev == temp:
    print("It's a plaindrome")
else:
    print("It's not a plaindrome")
