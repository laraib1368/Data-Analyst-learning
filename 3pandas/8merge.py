import pandas as pd
data1={"emp_id":['emp1','emp2','emp3','emp4','emp5','emp6'],
       "Name":['john','peter','harry','james','jack','david'],
       "salary":[1000,2000,3000,4000,5000,6000]}
data2={"emp_id":['emp1','emp2','emp3','emp4','emp5','emp6'],
       "age":[21,22,23,24,25,26]}
df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)
print(df1)
print()
print(df2)
print(pd.merge(df1,df2))

#2
data3={"emp_id":['emp1','emp2','emp3','emp4','emp5','emp6'],
       "Name":['john','peter','harry','james','jack','david'],
       "salary":[1000,2000,3000,4000,5000,6000]}
data4={"emp_id":['emp1','emp7','emp3','emp4','emp5','emp6'],
       "age":[21,22,23,24,25,26]}
df3=pd.DataFrame(data3)
df4=pd.DataFrame(data4)
print(df3)
print()
print(df4)
#print(pd.merge(df3,df4,how="inner"))#uncommon values will be dropped
print(pd.merge(df3,df4,how="outer"))#uncommon values will be considered as null
#print(pd.merge(df3,df4,how="left"))
#print(pd.merge(df3,df4,how="right"))


