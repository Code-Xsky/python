# Handling duplicates values

import pandas as pd

a = pd.read_excel("C:/Users/PC/Documents/Mail-merge.xlsx")


print(a["First Name"].duplicated().sum()) # It will print the duplicate value and and their sum
print("********************************************Break 1*************************************************")

# It will delete the all duplicate value in the mentioned column
  
print(a.drop_duplicates("First Name")) # It will delete the duplicates value from the First Name column
print("********************************************Break 2*************************************************")


# Handling Nan values

a2 = pd.read_excel("C:/Users/PC/Documents/Mail-merge.xlsx")
print(a2)
print("********************************************Break 3*************************************************")

print(a2.dropna()) # It will delte all the null value but it's not the correcat approach
print("********************************************Break 4*************************************************")

import numpy as np
a2["Phone"] = a2["Phone"].replace(np.nan, 9156201562)
print(a2) # It is the right method to handle null values without affecting the data
print("********************************************Break 5*************************************************")

print(a2.fillna("Hi")) # It will fill all the null value but it's not a right approach
print("********************************************Break 6*************************************************")

print(a2.fillna(method = "bfill")) # It will fill the nan values backward
print("********************************************Break 7*************************************************")

print(a2.fillna(method = "ffill")) # It will fill the nan values forward
print("********************************************Break 8*************************************************")