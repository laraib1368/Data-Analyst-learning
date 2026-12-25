import pandas as pd
data=pd.read_excel("employee_groupby_data.xlsx")
print(data)
gp=data.groupby(['department','gender']).aggregate({"EEID":"count"})
print(gp)


#2
data2= pd.read_excel("employee_country_salary_gender_20_rows(1).xlsx")
print(data2)
gp2= data2.groupby(['Country','Gender']).aggregate({"Age":"min","Salary":"max"})
print("####### 2nd query ######")
print(gp2)