student={"name":"David","class":6,"roll no":36}
#get
x=student.get("name")
print(x)

#item
y=student.items()
print(y)#output will be in the form of tuple

#key
z=student.keys()
print(z)

#values
a=student.values()
print(a)

#copy
b=student.copy()
print(b)# it will create the copy of the dictionary

#setdefault
c=student.setdefault("name","jhon")
print(c)
#update
#pop
#popitem
#clear


#nested dictionaries
employee={1:{"name":"david","age":19,"gender":"male"},
          2:{"name":"lisa","age":20,"gender":"female"},
          3:{"name":"peter","age":21,"gender":"male"}}
print(employee[3])
print(employee.keys())
print(employee.values())
print(employee.items())
print(employee[1]['name'])
print(employee[2]['age'])