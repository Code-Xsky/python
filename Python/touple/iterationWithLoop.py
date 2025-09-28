# Simple iteration of list using for loop
a = "Shantanu Dhara", "Rumela Dhara", 10, 20
print(type(a))

for i in a:
    print(i)

print("********Break 1********")

# Iteration using for loop with range and length

for i in range(len(a)):
    print(a[i]) 

print("********Break2 ********")

# Iteration using while loop 
i = 0
while i < len(a):
    print(a[i])
    i+= 1

print("********Break 3********")

# Short-hand for loop

[print(i) for i in a]