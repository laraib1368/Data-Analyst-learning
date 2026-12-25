#Sets: unordered data, every element is unique and mutable, written inside the curly brakets{},
a={"john","peter","lisa","david"}
print(a)
print(type(a))
for i in a:
    print(i)

#Functions
#add
b={"john","peter","lisa","david"}
b.add("thor")
print(b)

#pop
c={"john","peter","lisa","david"}
c.pop()
print(c)

#remove
d={"john","peter","lisa","david"}
d.remove("peter")
print(d)

# discard
e={"john","peter","lisa","david"}
e.discard("david")
print(e)

# copy
f={"john","peter","lisa","david"}
g=f.copy()
print(g)

h={"ironman","hulk","thor","Captain America"}
i={"superwoman","batman","wonder-woman"}
j={"hulk","thor"}
#isdisjoint
print(h.isdisjoint(i))
print(h.isdisjoint(j))

#issubset
print(h.issubset(i))
print(j.issubset(h))

#issuperset
print(h.issuperset(j))

#update
h1={"ironman","hulk","thor","Captain America"}
i1={"superwoman","batman","wonder-woman"}
j1={"hulk","thor","spiderman"}
h1.update(j1)
print(h1)
#clear
#h.clear()
#print(h)

#union
print("union is:",h.union(j))
#difference
print("difference is :",h.difference(j))

#difference update
#h.difference_update(j)
#print("difference update is:",h)

#intersection
print("intersection is :",h.intersection(j))

# intersection update
#h.intersection_update(j)
#print("intersection update is:",h)

# symmetric difference
print("symmetric_difference is :",h.symmetric_difference(j))

# symmetric difference update
#h.symmetric_difference_update(j)
#print(h)
