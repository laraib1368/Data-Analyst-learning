a={12,56,34,8,90,1,6,57}
#Q1 Write a program to find the min and max in a set
maximum=max(a)
minimum=min(a)
print("maximum is",maximum)
print("minimum is",minimum)

#Q2 Write a program to find the common elements in in three lists using sets
a=[1,3,5,6]
b=[2,4,5,6,7]
c=[1,2,5,6,7]
a1=set(a)
b1=set(b)
c1=set(c)
print("The common elements in the set are:",a1&b1&c1)


#Q3 Write a program to find the difference between two sets
x={1,3,5,6}
y={2,4,5,6,7}
print("the difference is:",x.difference(y))
#Q4 Write a python program to remove the item from the set if it is present in the set
x.discard(1)
print(x)
#Q5 Write a program to check if a set is a  subset of another set
m={1,2,3,4,5}
n={3,4,5}
print(n.issubset(m))