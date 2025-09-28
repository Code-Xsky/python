import numpy as np

b = np.array(["Ritu", "Rishav"])
c = np.array(["Shantanu", "Rumi", "Bani", "Sitesh"])
a = np.array(["Shantanu", "Rumi"])

print(type(a))

print(np.concatenate([a, b]))
print(np.hstack([a, b])) # Horizontal 
print(np.vstack([a, b])) # Horizontal 
b = np.split(c, 2)
print(b)
print("*************Break 1*************")

x = np.array([10, 20, 30, 40, 50])
print(np.insert(x, 1, 60)) # It insert in a place in which index we need
print(np.append(x, 60)) # It append the value in the last of the array
print(np.delete(x, 1)) # It delete the value from the array
print("*************Break 2*************")

y = np.array([2, 1, 4, 5, 3])
print(np.sort(y)) # It sort in acending order
q = np.where(y % 2 == 0) # Finding array
print(q)
ss = np.array([10, 20, 30, 40])
ss = np.searchsorted(ss, 30)
print(ss)

print("*************Break 3*************")
# filtering of arrays in different ways

ar = np.array([10, 20, 30, 40])

fa = [True, False, True, False]
new = ar[fa]
print(new)


arr = np.array([10, 20, 30, 40])

fa = arr > 25
new = arr[fa]
print(new)
