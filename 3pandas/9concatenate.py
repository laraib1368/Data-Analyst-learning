import pandas as pd
data1={"emp_id":['emp1','emp2','emp3','emp4','emp5','emp6'],
       "Name":['john','peter','harry','james','jack','david'],
       "salary":[1000,2000,3000,4000,5000,6000],
       "age":[21,22,23,24,25,26]}
data2={"emp_id":['emp7','emp8','emp9','emp10','emp11','emp12'],
       "Name":['edward','michael','joseph','alex','robert','george'],
       "salary":[1000,2000,3000,4000,5000,6000],
       "age":[21,22,23,24,25,26]}
df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)
print(df1)
print()
print(df2)
print(pd.concat([df1,df2]))