#Modules are (.py) files,that contains sets of functions you want to include in your program
#1) Built-in modules
#datetime
import datetime
x=datetime.datetime.now()
print(x)
y=datetime.datetime(2004,11,11)
print(y)
print(y.strftime("%a %b %d  %y"))
print(y.strftime("%A %B %D %Y"))
#random
import random
print(random.randint(1,100))
l=["heads","tails"]
print(random.choice(l))


#math
import math
a=max(12,5,8,100)
print(a)
b=pow(2,2)
print(b)
c=math.sqrt(169)
print(c)

#absolute
d=-100
print(abs(d))  #absolute ill give the output as a positive number

#floor
e=math.floor(12.75)
print(e)

#ceil
f=math.ceil(12.75)
print(f)


#creation of module: To create a module, all you need to do is create a .py file in a similar path to your python file.Inside that file you
# can add required functions you need your program to perform
#To call the module inside your program , all you need to do is use import keyword followed by the name
# of your .py file

import module_creation
g= module_creation.add(3, 8)
print(g)




