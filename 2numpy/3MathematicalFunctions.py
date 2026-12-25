import numpy as np
a=np.array([[1,2,3],[0,5,6]])
b=np.array([[4,5,6],[1,2,3]])
#1)Addition
print("1st:",a+b)
print("2nd:",np.add(a,b))

#2)Subtraction
print("1st:",a-b)
print("2nd:",np.subtract(a,b))

#3)Multiplication
print("1st:",a*b)
print("2nd:",np.multiply(a,b))

#4)Divide
print("1st:",a/b)
print("2nd:",np.divide(a,b))

#5)Power
arr1 = np.array([[1,2,3],[0,5,6]])
arr2 = np.array([2])
print(np.power(arr1,arr2))

#6)Square
arr3=np.array([4,9,16,49,169])
print(np.sqrt(arr3))