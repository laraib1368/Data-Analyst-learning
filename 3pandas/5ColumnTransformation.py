import pandas as pd
df=pd.read_excel('employee_bonus_data.xlsx')

df.loc[df['Bonus %'] == 0, 'Gets Bonus'] = "no bonus"
df.loc[df['Bonus %'] > 0, 'Gets Bonus'] = "bonus"

print(df)


#new concept
data=pd.read_excel('student_names_data.xlsx')
print(data)
data['Full name']= data['First Name'].str.capitalize() + ' ' + data['Last Name'].str.capitalize()
print(data)