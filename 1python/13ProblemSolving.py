#fibonacci series
"""a=0
b=1
print(a)
print(b)
for i in range(1,10):
    c=a+b
    a=b
    b=c

    print(c)"""
# prime numbers#'
'''number=int(input("Enter a number: "))
if number<=1:
    print("It is not a perfect number")
else:
    for i in range(2,number):
        if number%i==0:
            print("it is not a prime number")
            break
    else:
        print("it is a prime number")'''
#palindrome numbers
"""num = int(input("Enter a number: "))
temp=num
rev=0
while num>0:
    dig=num%10
    rev= rev*10+dig
    num=num//10
if rev==temp:
    print("It is a palindrome number")
else:
    print("It is not a palindrome")"""
#area calculator
print("*****AREA CALCULATOR")
while True:
    print("""Press 1 to get the area of square
    press 2 to get the area of rectangle
    press 3 to get the area of circle
    press 4 to get the area of triangle
    """)
    choice = int(input("Enter your choice: "))

    if choice == 1:
        while True:
            length = float(input("Enter length: "))
            area = length * length
            print("The area of square is ", area)
            repeat = input("Do ypu want to try again with square?(yes/no)")
            if repeat == "no" or repeat == "No":
                break


    elif choice == 2:
        while True:
            length = float(input("Enter length: "))
            width = float(input("Enter width: "))
            area = length * width
            print("The area of rectangle is ", area)
            repeat = input("Do ypu want to try again with rectangle?(yes/no)")
            if repeat == "no" or repeat == "No":
                break


    elif choice == 3:
        while True:
            radius = float(input("Enter radius: "))
            area = (22 / 7) * (radius ** 2)
            print("The area of circle is ", area)
            repeat = input("Do ypu want to try again with circle?(yes/no)")
            if repeat == "no" or repeat == "No":
                break


    elif choice == 4:
        while True:
            height = float(input("Enter height: "))
            base = float(input("Enter base: "))
            area = 0.5 * height * base
            print("The area of triangle is ", area)
            repeat = input("Do ypu want to try again with triangle?(yes/no)")
            if repeat == "no" or repeat == "No":
                break


    else:
        print("Invalid choice")

    repeat1=input("Do you want repeat the menu again?(yes/no)")
    if repeat1 == "no" or repeat1 == "No":
          break