#Dictionary:allows to write the data in te form of keys and values,dictionaries are enclosed in {} ,
# keys and values are separated by : key value pair is separated by comma (,)
student={"name":"David","class":6,"roll no":36}
#print all the key names one by one
for i in student:
    print(i)


#print all the values
for i in student:
    print(student[i])


#using value funtion
for i in student.values():
    print(i)


#print both key and value
for i,j in student.items():
    print(i,":",j)
