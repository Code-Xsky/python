a = {"Shantanu", "Age", "Rumi", "Shantanu"}
print(a)
print(sorted(a))


#  Function of sets

a.add("Ritu")
print(a)
print("********Break 1********")

a.remove("Age")
print(a)
print("********Break 2********")

a.discard("Age")
print(a)
print("********Break 3********")

c = {"Bubai", "Rakesh", "Shantanu"}
print(a.union(c))

print("********Break 4********")
x = a.difference(c)
print(x)
print("********Break 5********")