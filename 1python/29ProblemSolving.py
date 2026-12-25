#Q1 Write a function to find maximum of three numbers in python
def m(x,y,z):
    return max(x,y,z)
print(m(13,4,5))

#Q2 Write a function to create and print a list where the values are square of numbers between 1 and 30
def create_list():
    l=[]
    for i in range(1,31):
        l.append(i**2)
    return l
print(create_list())

#Q3 Write a function that takes a number as a parameter and check if the number is prime or not
def check_prime(num):
    if num ==1:
        print("It is not prime a number")
    elif num ==2:
        print("It is not prime a number")

    elif num % 2 == 0:
        print("It is not prime a number")

    else:
        print("It is a prime number")


check_prime(37)



#Q4 Write a python function to sum all the numbers in the list
def summ():
    l=[1,2,3,4,5,6,7]
    print("Sum of the list is:",sum(l))
summ()

#2nd code
def add(num):
    total=0
    for i in num:
        total= total +i
    return total
print(add([12,4,5,6,7,8]))

#code3
def add(numbers):
    if len(numbers)==1:
        return numbers[0]
    else:
        return (numbers[0] + add(numbers[1:]))
print(add([12,4,5,6,7,8]))

#Q5 Write a python program to solve the fibonacci sequence along the recursion
def fs(num):
    if num ==1:
        return(0)
    elif num ==2:
        return(1)
    else:
        return(fs(num-1)+fs(num-2))
print(fs(9))