import pandas as pd

#pivoting
data={"keys":["k1",'k2','k1','k2'],
      'names':['john','peter','ben','david'],
      'houses':['red','blue','yellow','red'],
      'grades':['7th','8th','9th','10th']
      }
df=pd.DataFrame(data)
print(df)
print()
print(df.pivot(index='keys',columns='names',values=['grades','houses']))


#melting
data2={'names':['john','peter','ben','david'],
      'houses':['red','blue','yellow','red'],
      'grades':['7th','8th','9th','10th']
      }
df2=pd.DataFrame(data2)
print(df2)
print()
print(df2.melt(id_vars='names',value_vars=['houses','grades']))

print(df2.melt(id_vars='names',value_vars=['houses','grades'],var_name='Houses and grades',value_name='values'))
print()