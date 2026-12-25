import pandas as pd
data={"Name":["John","Peter","Lisa"],
      "Age":[20,30,40],
      "Salary":[1000,2000,3000]}
df=pd.DataFrame(data)
print(df)
data1 =pd.read_csv("C:/Users/Chishty Computer/Desktop/pandas/Pandas1/sales_data_sample.csv",encoding="latin1")
print(data1)
data2 =pd.read_excel("C:/Users/Chishty Computer/Downloads/students_data.xlsx")
print(data2)