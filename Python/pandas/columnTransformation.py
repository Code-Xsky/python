import pandas as pd

a = pd.read_excel("C:/Users/PC/Documents/All Excel/Practice File/BikeSales2021.xlsx")

# Part 1 column transformation condition

# a.loc[(a["Customer_Age"] < 24), "Customer_Group"] = "Youth"
# a.loc[(a["Customer_Age"] <= 34), "Customer_Group"] = "Young Adults"
# a.loc[(a["Customer_Age"] >= 35 ), "Customer_Group"] = "Adults"

# Part 2 column transformation concatenate

a["Full_Name"] = a["First_Name"] +" "+  a["Last_Name"]
print(a)

# Part 3 column transformation short month

def extract(value):
    return value[0:3]

a["Short_Month"] = a["Month"].map(extract)
print(a)


# Part 3 column transformation group by

# gp = a.groupby(["Full_Name", "Customer_Gender"]).agg({"Customer_Gender": "sum"})
# print(gp)


gp = a.groupby(["Full_Name"]).agg({"Cost": "mean", "Customer_Age": "mean"})
print(gp)


a["High_Revenue"] = a["Revenue"].max()
print(a)