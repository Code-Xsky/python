# Pivoting 

import pandas as pd

data1 = {
    "Names": ["Shantanu", "Bubai", "Rumi", "Ritu"],
    "Houses": ["K1", "K2", "K1", "K2"],
    "Colour": ["Red", "Blue", "Green", "Yellow"]
}

df1 = pd.DataFrame(data1)
print(df1.pivot(index="Names", columns="Houses", values="Colour"))

print("*********************************************************")
# Melting  

data2 = {
    "Names": ["Shantanu", "Rumi", "Rudra", "Ritu"],
    "Gender": ["M", "F", "M", "F"],
    "Age": [21, 21, 21, 21]
}

df2 = pd.DataFrame(data2)
print(pd.melt(df2, id_vars=["Names"], value_vars=["Gender"])) # Simple melting
print("*********************************************************")
print(pd.melt(df2, id_vars=["Names"], value_vars=["Gender", "Age"])) # Simple 
print("*********************************************************")
print(pd.melt(df2, id_vars=["Names"], value_vars=["Gender", "Age"],var_name="Genders", value_name= "Ages")) # Changing the variable heading and value heading