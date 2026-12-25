#Recursion: means a function can call itself , giving us a benefit of looping through data
# in order to get the result
#def hello():
 #   print("Hello World")
  #  return hello()
#print(hello())#hello world will print 996 times


def fact(n):
    if(n==1):
        return 1
    else:
        return n*fact(n-1)
print(fact(5))
