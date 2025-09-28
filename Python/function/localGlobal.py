# Local variable

x = 10
print("First variable is: ", x)

def hello():
    x = 11
    return x
print(hello())

print(x)

# Global variable

x = 10
print("First global variable is: ", x)

def hello():
    global x
    x = 11
    return x
print(hello())

print(x)