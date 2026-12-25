import numpy as np
import statistics as st

a=np.array([200,300,150,130,200,280,170,188])
print(np.mean(a))
print(np.median(a))
print(st.mode(a))
print(np.std(a))
print(np.var(a))

#coefficient of correlation
#-1 inversely proportional relationship
#1represents direct proportional relationship
#0 means no relationship (neutral)
tobacco_consumption=[30,50,10,30,50,40]
deaths=[100,120,70,100,120,112]
print(np.corrcoef(tobacco_consumption,deaths))

price=[300,100,350,150,200]
sales=[10,20,7,17,3]
print(np.corrcoef(price,sales))