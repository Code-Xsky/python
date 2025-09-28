# Phase 1 ** Simple merge of 2 data **

# import pandas as pd

# data1 = {
#     "EMP ID": ["E01", "E02", "E03"],
#     "Name": ["Shantanu", "Rumi", "Bappa"],
#     "Age": [21, 21, 25],
# }

# data2 = {
#     "EMP ID": ["E01", "E02", "E03"],
#     "Salary": [100000, 50000, 80000]
# }


# df1 = pd.DataFrame(data1)
# df2 = pd.DataFrame(data2)

# # print(df1)
# # print(df2)
# print("_________________________________________________")
# print(pd.merge(df1, df2, on = "EMP ID"))


# Phase 2 ** Simple merge of 2 data with nan value**

# import pandas as pd

# data1 = {
#     "EMP ID": ["E01", "E02", "E03", "E04"],
#     "Name": ["Shantanu", "Rumi", "Bappa", "Rudra"],
#     "Age": [21, 21, 25, 20],
# }

# data2 = {
#     "EMP ID": ["E01", "E04", "E05", "E06"],
#     "Salary": [100000, 50000, 80000, 40000]
# }


# df1 = pd.DataFrame(data1)
# df2 = pd.DataFrame(data2)

# # print(df1)
# # print(df2)
# print("_________________________________________________")

# a = print(pd.merge(df1, df2, on = "EMP ID", how= "left"))
# # a = print(pd.merge(df1, df2, on = "EMP ID", how= "right"))



# Phase 3 ** Simple join of 2 data **


import pandas as pd

data1 = {
    "EMP ID": ["E01", "E02", "E03", "E04"],
    "Name": ["Shantanu", "Rumi", "Bappa", "Rudra"],
    "Age": [21, 21, 25, 20],
}

data2 = {
    "EMP ID": ["E05", "E06", "E07", "E08"],
    "Name": ["Shantanu", "Rumi", "Bappa", "Rudra"],
    "Age": [21, 21, 25, 20],
}


df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)
print(pd.concat([df1, df2]))
