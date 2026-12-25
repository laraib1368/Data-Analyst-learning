#Local Variable: Local Variables are restricted to only one block of code and cannot be changed
# throughout the program
x=30
print("this is 1st variable:",x)
def hello():
    x=25
    return ('this is 2nd variable',x)
print(hello())
print(x)

#Global Variable: Global Variables are not  restricted to only one block of code and can be changed
# throughout the program
x=30
print("this is 1st variable:",x)
def hello():
    global x
    x=25
    return ('this is 2nd variable',x)
print(hello())
print(x)