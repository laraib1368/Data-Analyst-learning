#list is mutable
#list comprehension function: if you want to copy the list into another list we will use list comprehension functions
l1=[20,30,40,50]
l2=[]
for i in l1:
    if i<=30:
       l2.append(i)
print("This is l1 list:",l1)
print("This is l2 list:",l2)
l3=[i for i in l1]
print(l3)