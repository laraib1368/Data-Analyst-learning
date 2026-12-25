#Functions: are a set of code, which once created, they can be used throughout the program
#Functions help break our program into smaller parts and helps it ook more organized and manageable
#Declaration of Function:
# 1) Define the function(body)
# 2) Call the function(name)
def m():
    a=2
    b=3
    print(a*b)
m()

#Parameters: are the variables written inside the () with the name of the function
#Arguments: are the values passed to the parameters while calling the function
def add(x,y):#parameters
    print(x+y)
add(3,4)#Arguments
add(5,6)

def r(l,w):
    print("The area of rectangle is:",l*w)
r(2,3)
r(3,3)