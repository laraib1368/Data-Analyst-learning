#functions of string
"""a.isalnum()
a.isalpha()
a.isdecimal()
a.isdigit()
a.islower()
a.isupper()
a.isspace()
a.title()"""


a="hello"
b="123hello"
c="123456"
d="HELLO"
e=""
f="HELLO 123"
g="1.2345"


"""print(a,a.isalnum())
print(b,b.isalnum())
print(c,c.isalnum())
print(d,d.isalnum())
print(e,e.isalnum())
print(f,f.isalnum())
print(g,g.isalnum())"""
"""print(a,a.isalpha())
print(b,b.isalpha())
print(c,c.isalpha())
print(d,d.isalpha())
print(f,f.isalpha())
print(g,g.isalpha())
print(a,a.isdecimal())
print(b,b.isdecimal())
print(c,c.isdecimal())
print(d,d.isdecimal())
print(e,e.isdecimal())
print(f,f.isdecimal())
print(g,g.isdecimal())
print(a,a.isdigit())
print(b,b.isdigit())
print(c,c.isdigit())
print(d,d.isdigit())
print(e,e.isdigit())
print(f,f.isdigit())
print(g,g.isdigit())
print(a,a.isnumeric())
print(b,b.isnumeric())
print(c,c.isnumeric())
print(d,d.isnumeric())
print(e,e.isnumeric())
print(f,f.isnumeric())
print(g,g.isnumeric())"""
print(a,a.endswith("o"))
print(a,a.startswith("h"))
print(a,a.swapcase())#capital smaller ,smaller capital
l="  ****Harry Potter****     "
print(l.strip("*, "))
k="Hello.My name is John.I am 21 years old"
print(k.split("."))
u="Urva Laraib"
#x= u.ljust(20)
#print(x,"is a gril")
#y=u.rjust(20)
#print(y,"is a gril")
#print(u.replace("Urva","Urwa"))
#print(u.rindex("Urva"))
#print(u.rfind("Urva"))