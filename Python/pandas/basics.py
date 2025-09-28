# Dataframe creation

import pandas as pd

data = {
    "Name": ["Shantanu", "Rumi", "Bappa"],
    "Age": [21, 21, 25],
    "Salary": [100000, 50000, 80000]
}

df = pd.DataFrame(data)
print(df)


a = pd.read_excel("C:/Users/PC/Documents/Mail-merge.xlsx")
print(a)


