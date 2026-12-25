import pandas as pd
data =pd.read_csv("company_data.csv",encoding="latin1")
print(data)
print(data["EEID"].duplicated().sum())
print(data.drop_duplicates("EEID"))