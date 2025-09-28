# Gathering information about data

import pandas as pd

a = pd.read_excel("C:/Users/PC/Documents/Mail-merge.xlsx")
print(a.head(8)) # It will print the top 8 rows of the data from starting to 8th no.
print("********************************************Break 1*************************************************")
print(a.tail(8)) # It will print the bottom 8 rows of the data from ending to 8th no.
print("********************************************Break 2*************************************************")
print(a.info()) # It will print the data type and their information
print("********************************************Break 3*************************************************")
print(a.describe()) # It will print all numerical value and run sum function to understand the data better
print("********************************************Break 4*************************************************")
print(a.isnull().sum()) # It will print the null value and and their sum
print("********************************************Break 4*************************************************")
print(a["First Name"].duplicated().sum()) # It will print the duplicate value and and their sum

print("********************************************Break 5*************************************************")

# ** Data compare in using pandas **

data1 = {
    "Fruits": ["Mango", "Apple", "Cucumber"],
    "Quantity": [15, 10, 5],
    "Price": [100, 150, 50]
}

data2 = {
    "Fruits": ["Mango", "Apple", "Cucumber"],
    "Quantity": [12, 15, 3],
    "Price": [120, 140, 30]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)
print(df1)
print(df2)


print(df1.compare(df2))
print("**************************************************")
print(df1.compare(df2, align_axis= 0))
print("**************************************************")
print(df1.compare(df2, keep_shape= True))
