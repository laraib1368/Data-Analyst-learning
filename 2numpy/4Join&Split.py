import numpy as np
a=np.array([7,8,9])
b=np.array([17,18,19])

#Concatenate
print(np.concatenate([a,b]))

c=np.array([[4,5,6],[7,8,9]])
d=np.array([[1,2,3],[17,18,19]])
print("Here value of axis is:=0:",np.concatenate([c,d],axis=0))
print("Equal to axis =0:",np.vstack([c,d]))
print("Here value of axis is:=1:",np.concatenate([c,d],axis=1))
print("Equal to axis =1:",np.hstack([c,d]))

#Split
e=np.array([1,2,3,17,18,19])
f=np.split(e,3)
print(f)
print(f[1])

