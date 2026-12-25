#write a program to find the sum of even numbers upto 50
sum = 0
for i in range(1,51):
    if i % 2 == 0:
        sum +=i
print ("The sum of even number is:", sum)
# write a program to write the first 20 numbers and their squared numbers
squared=0
for i in range(1,21):
    print(i,i**2)
# Write a program to find the sum of first odd numbers using while loop
n=0
sum=0
while n<=20:
    if n % 2 != 0:
        sum +=n
    n += 1
print ("the sum of 1st 10 odd numbers is:",sum)
# write a program to check if a number is divisible by 8 and 12 upto 100 numbers
for i in range(1,101):
    if i %8==0 and i%12==0:
        print (i)
# write a program for a billing system in super market
while True:
    name= input("Enter your name: ")
    total=0
    while True:
        print("Enter the Amount and Quantity")
        amount=float(input("Enter the Amount: "))
        quantity=float(input("Enter the Quantity: "))
        total+=amount*quantity

        repeat=input("Do you add the more items or not:")
        if repeat=="no" or repeat=="No":
            break
    print ("-"*40)
    print("Name:",name)
    print("Amount to be paid:",total)
    print("-" * 40)
    print("***Happy Shopping***")
    repeat1=input("Do you want to go to next customer? (Yes/No)")
    if repeat1 == "no" or repeat1 == "No":
        break






