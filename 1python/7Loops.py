'''
typer of lopps
1) for loop
syntax
for(variable) in range (1,6):
code
for i in  range (1,6,2):
    print(i)
2)while loop
syntax
while[condition]
   [body of while]
    [increment]
code
n=0
while n<5:
    print(n)
    n+=1
3)while true loop(infinite loop, to break it we use break statement)
code
while True:
    number = int(input("Enter a number: "))
    number2 = int(input("Enter another number: "))
    sum = number + number2
    print(sum)
    repeat = (input("do you want to stop the program "))
    if repeat == "yes":
        break
4)Nested for loop
for i in range(1,3):
    for j in range(1,6):
      print(j,end="")# used the end to print the j in loop in one line(horizontally)
    print()
pattern code example
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()
5) for loop with conditional statement
cod example
for i in range(1,6):
    if i ==5:
        print("Add this number to fav")
    print(i)
example to find the common multiples of any two numbers
for i in range(1,101):
    if i%12==0 and i%8==0:
        print (i)
6) while loop with conditional statement
code example
n=1
while n<11:
    if n==3:
        print ("Add thi number to fav")
    else:
        print (n)
    n+=1



'''





