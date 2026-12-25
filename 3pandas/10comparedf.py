import pandas as pd
data={"Fruits":["apple",'guava','grapes','mango','orange'],
      "Price":[250,100,300,500,400],
      "Quantity":[6,10,3,5,4]}
df=pd.DataFrame(data)
print(df)
data2=df.copy()
df2=pd.DataFrame(data)
print(df2)

df2.loc[0,'Price']=3000
df2.loc[1,'Price']=4000
df2.loc[3,'Price']=5000
df2.loc[0,'Quantity']=80
df2.loc[1,'Quantity']=60
df2.loc[3,'Quantity']=70
print()
print(df2)


#2
#default axis=1 hota hai

#print(df.compare(df2,align_axis=0))
print(df.compare(df2,keep_equal=True))
print(df.compare(df2,keep_shape=True))

