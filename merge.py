import pandas as pd

df1 = pd.read_csv('Student_Data_With_NULLs.csv', encoding="cp1258")
df2 = pd.read_csv('Student_Data_2.csv', encoding="cp1258")

# print(df1)
# print(df2)

# mergeDF = pd.merge(df1, df2, on='ID', how = 'inner')
# print(mergeDF)

df = pd.concat([df1, df2], axis = 0)

print(df)