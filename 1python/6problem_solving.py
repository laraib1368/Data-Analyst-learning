'''write  program to determine the number is positive or negative
num=int(input("Enter a number: "))
if num%2==0:
    print("Number is POSITIVE")
else:
    print("Number is NEGATIVE")
Q2) Create a area calculator
print("*****AREA CALCULATOR")
print("""Press 1 to get the area of square
press 2 to get the area of rectangle
press 3 to get the area of circle
press 4 to get the area of triangle
""")
choice=int(input("Enter your choice: "))
if choice==1:
    length=float(input("Enter length: "))
    area=length*length
    print("The area of square is ",area)
elif choice==2:
    length=float(input("Enter length: "))
    width=float(input("Enter width: "))
    area=length*width
    print("The area of rectangle is ",area)
elif choice==3:
    radius=float(input("Enter radius: "))
    area=(22/7)*(radius**2)
    print("The area of circle is ",area)
elif choice==4:
    height=float(input("Enter height: "))
    base=float(input("Enter base: "))
    area=0.5*height*base
    print("The area of triangle is ",area)
else:
    print("Invalid choice")
 Q3) Writs a program to check whether a letter is vowel pr not
 letter = input("Enter a letter: ")
if (letter in 'aeiou')or (letter in 'AEIOU'):
    print ("It is a vowel")
else:
    print("It is NOT a vowel")
Q4) Write a program to check whether a entered number is 1 digit,2 digit.....,5 digit
num=int(input("Enter a number: "))
if (num>=0)and (num<=9):
    print("Number is 1 digit")
elif(num>=10) and (num<=99):
    print("Number is 2 digit")
elif(num>=100) and (num<=999):
    print("Number is 3 digit")
elif(num>=1000) and (num<=9999):
    print("Number is 4 digit")
else:
    print("Number is 5 digit")
'''


