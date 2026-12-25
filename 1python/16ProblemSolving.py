a = ['Ross',"Rachel","Monica","Joe"]
#write a program to swap 1st and 4th element
a[0],a[3]=a[3],a[0]
print(a)
#Write a program to add a new value at 2nd position
a.insert(1,"Phoebe")
print(a)
#Write a program to delete value from 3rd position
a.pop(2)
print(a)
#Write a program to multiply all the numbers in the list
b=[13,7,12,10]
mul=1
for i in b:
    mul*=i
print(mul)
print(b)
#Write a program to get the largest number from the list
b.sort()
print("The Largest element is",b[-1])

#Write a program to get the smallest number from the list
print("The smallest element is",b[0])