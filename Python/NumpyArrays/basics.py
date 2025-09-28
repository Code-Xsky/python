import numpy as np

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

print(a)
print(b)
print("__________")
print(a+b)
print("*************Break 1*************")


# Slicing of array are same as list slicing

a1 = [10, 20, 30]
print(a1[::-1])
print("__________")
a2 = np.array([[10, 20, 30], [40, 50, 60]])
print(a2[0:3, 0:3])
print(a2[0, 1:3])
print(a2[1, 1:3])
print("*************Break 2*************")

# Direct mathamatic operation in numpy arrays not possible in list

l1 = np.array([[10, 20, 30], [10, 20, 30]])
print(l1 * l1)
print("*************Break 3*************")

# Different array methods

x = np.array([[10, 20, 30], [40, 50, 60]])
print(np.size(x))
print(np.ndim(x))
print(np.shape(x))
print(len(x))


