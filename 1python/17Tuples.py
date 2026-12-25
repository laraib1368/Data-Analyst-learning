#Tuples are um-mutable,ordered,can use () or can also be declared without it,
#multiples data types can be written in the tuples,once created, can not be changed
#Slicing in tuple
a="Samsung","Nokia","Vivo","Redmi",3,0.99
print(type(a))
print(a[::-1])
print(a[::2])

#for loop
#for i in a:
 #   print(i)

#along with range and length in for loop
#for i in range(len(a)):
 #   print(a[i])

#while
i=0
while i<len(a):
    print(a[i])
    i+=1

#conversion in tuple : if you want to add anything in tuple change it's type into list
# then can add the thing and can also convert it back into tuple
print("Before conversion:",type(a))
a=list(a)
print("After conversion:",type(a))
a.append("Google pixel")
print(a)
a=tuple(a)
print("converting list into tuple:",type(a))

