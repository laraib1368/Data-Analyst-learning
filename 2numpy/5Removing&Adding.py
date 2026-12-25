import numpy as np
a=np.array([[1,2,3],[4,5,6],[7,8,9]])
b=np.array([10,20,31,40])

#append: will add the element at last
print(np.append(a,[100]))

#insert
print(np.insert(b,2,500))  #array,index, value (1-D array)
print(np.insert(a,2,500,axis=1))# for 2-D array
print(np.insert(a,2,500,axis=0))

#Delete
print("Actual (a) array",a)
print("After deletion of element:",np.delete(a,5))
print("AXIS = 0",np.delete(a,1,axis=0))
print("AXIS = 1",np.delete(a,1,axis=1))

#Sort
a1=np.array([[16,17,18],[20,15,14],[13,11,12]])
b1=np.array([100,2,130,40,10])

print("Sorting of array")
print("2-D array",np.sort(a1))
print("1-D array",np.sort(b1))

#Search
print("Searching of array")
s=np.where(b==30)
print(s)
print(np.where(b%2==0))

#Search sorted
search_sorted=np.array([1,2,3,4])
ss=np.searchsorted(search_sorted,3)
print("search sorted array",ss)

#filter
arr=np.array([1,2,3,4])
f=[True,False,True,False]
new=arr[f]
print("Filtered array",new)
f2=arr>2
new2=arr[f2]
print("Filtered array",new2)
