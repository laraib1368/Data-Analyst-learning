import pandas as pd
data= pd.read_excel("employee_bonus_data.xlsx")
data['updated bonus']=(data["Salary"]/100)*20
print(data)

#1
df={'Months':['Januray','February','March','April','May','June','July','August','September','October','November','December']}
a=pd.DataFrame(df)
print(a)
def extract(value):
    return value[0:3]
a['Short_month']=a["Months"].map(extract)
print(a)


