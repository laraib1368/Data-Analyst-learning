#Q1 dictionary into json format
#student_data={"name":"David","age":13,"marks":17}
import json
#print(type(student_data))
#data=json.dumps(student_data)
#print(type(data))



#Q2 access the value of the age from the given json data
#student_data="""{"name":"David","age":13,"marks":17}"""
#data=json.loads(student_data)
#print(data["age"])


#Q3 Pretty print following json data
#student_data={"name":"David","age":13,"marks":17}
#print(student_data)
#dta=json.dumps(student_data,indent=4,separators=(',','='))
#print(dta)


#Q4 Sort the following json keys and write them into file
#student_data={"name":"David","age":13,"marks":17}
#f=open("18demo.json", "w")
#data=json.dumps(student_data,indent=4,sort_keys=True)
#f.write(data)
#print("The data has been added")



#Q5 Access the nested key marks from the following nested data
student_data="""{"student":{
    "grade":{
        "name":"David","marks":{"Math":87}
        }}
        }"""


data=json.loads(student_data)
print(data["student"]["grade"]["marks"])
