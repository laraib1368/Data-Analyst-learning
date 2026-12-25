import pandas as pd
data =pd.read_csv("C:/Users/Chishty Computer/Desktop/pandas/Pandas1/sales_data_sample.csv",encoding="latin1")
print(data)
print(data.head(10))
print(data.tail(10))
print(data.info())#will tell us the data type
print(data.describe())
print(data.isnull())
print(data.isnull().sum())