import pandas as pd
import numpy as np
data =pd.read_csv("company_data.csv",encoding="latin1")
#print(data)
#print(data.isnull().sum())
#print(data.dropna())
#print(data.replace(np.nan,"#################"))# yeh har jagha jahan NaN hai wahan yeh dal dey ga
#data['Salary']=data['Salary'].replace(np.nan,"300,000")#yeh sirf salary waley mein replace kar deyga
#print(data)

#NEW QUERY
#data['Salary']=data['Salary'].replace(np.nan,92250.0)
#print(data)
#print(data["Salary"].mean())


#bfill(backword fill)
print(data)
print("The data is below is backword fill")
print(data.bfill())

#forward fil(ffill)
print("The data is below is forward fill")
print(data.ffill())