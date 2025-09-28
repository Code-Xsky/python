a = "helllo"
b = "Hello123"
c = "12345"
d = "HELLO"
e = " "
f = "Hello123"
g = "123.23" 
h = "well"
i = "shantanu"
j = "RUMELA"
k = "Shantanu + Rumela"
l = "Shantanu is going to school"
m = "Shantanu"
n = "Rumela"



print(a,": " ,a.isalpha())
print("*****************")

print(a,": " ,a.endswith("o"))
print("*****************")

print(a,": " ,a.startswith("h"))
print("*****************")

print(b,": " ,b.isalnum())
print("*****************")

print(c,": " ,c.isdigit())
print("*****************")

print(d,": " ,d.isupper())
print("*****************")

print(e,": " ,e.isspace())
print("*****************")

print(f,": " ,f.isalnum())
print("*****************")

print(g,": " ,g.isdecimal())
print("*****************")

print(h,": " ,h.islower())
print("*****************")

print(i,": " ,i.swapcase())
print("*****************")

print(j,": " ,j.swapcase())
print("*****************")

print(k,": " ,k.split(".")) 
print(k,": " ,k.split()) 
print("*****************")

print(l,": " ,l.strip())
print("*****************")

print(m,": " ,m.replace("Shantanu", "Rumela"))
print("*****************")

print(n,": " ,n[::-1])
print("*****************")

# String Slicing
print(n[0:6]) 