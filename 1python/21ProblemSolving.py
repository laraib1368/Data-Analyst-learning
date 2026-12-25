#Q1 write a python program to sort dictionary by values.
a={"a":12,"b":23,"c":6,"d":91,"e":45}
print(sorted(a.values()))

#Q2 Write a python script to print a dictionary where the keys are numbers
# between 1 and 15 and the values are square of keys.
b={}
for i in range (1,16):
    b[i]=i*i
print(b)

#Q3 Write a program to multiply all the items in a dictionary.
c={"a":1,"b":2,"c":3,"d":4,"e":5}
product=1
for i in c:
    product *=c[i]
print(product)

#Q4 Write a python program to sort a dictionary by key.
d={22:"b",21:"c",23:"e",11:"d",100:"a"}
print(sorted(d.keys()))