#  Dictionary Problems
# Sort a dictionary by it's value

a = {
    "Age2": 20,
    "Age1": 21,
    "Age3": 10
    }

b = sorted(a.values())
print(b)
print("*****************Break 1*****************")

# Write a program to print a dictionary where the keys are numbers 1 and 15 and the values 
# are square of keys

c = {} 
for i in range(1, 11):
    c[i] = i**2
print(c)
print("*****************Break 2*****************")


# Write a program to multiply all the values in dictionary

d = {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5}

item = 1
for i in d:
    item *= d[i]
print(item)
print("*****************Break 3*****************")

# Sort a dictionary by it's keys

a = {
    "Age2": 20,
    "Age1": 21,
    "Age3": 10
    }

b = sorted(a.keys())
print(b)
