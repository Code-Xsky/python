# Length of a list

a = ["Shantanu Dhara", "Rumela Dhara", 10, 20]
print(len(a))

print("**********Break 1**********")
# Count an occurance of particular element

print(a.count("Shantanu Dhara"))
print("**********Break 2**********")

# Add to the list

a.append("Ritu Dhara")
print(a)
print("**********Break 3**********")


# Add to specific location

a.insert(0, "Bani")
print(a)
print("**********Break 4**********")

# Remove from a list
a.remove(10)
print(a)
print("**********Break 5**********")

# Remove from a certain location

a.pop(3)
print(a)
print("**********Break 6**********")

# Index find

a.index("Shantanu Dhara")
print(a)
print("**********Break 7**********")

# Extend a list

b = ["Bappa Dhara", "Sitesh Dhara"]
a.extend(b)
print(a)
print("**********Break 8**********")

# Reverse the list

a.reverse()
print(a)

# Sort of list

c = [5, 4, 9, 1, 72, 10, 55, 20, 98, 100]
c.sort()
print(c)