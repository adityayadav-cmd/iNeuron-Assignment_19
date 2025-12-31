# Write  a python program to create a simple function which prints “MySirG” .
'''def adit ():
    print("MYSirG")
adit()'''

# Write a python program to create a function which expects two arguments and print them in the function body.
'''def adit(fname, lname):
    print(fname + lname)
adit("aditya " , "yadav")'''

# Write a python program to create a function which expects an unknown number of arguments.
'''def adit (a , b):
    print(a+b)
adit(25,25)'''

# Write a python program to create a function which expects kwargs arguments.

# Write a python program to create a function which expects a list as an argument.
'''a = [1,2,3,4,5,6]
def num ():
    for i in a:
        print(i)
num()'''

# Write a python program to create a function that finds a maximum of four numbers.
'''first = int(input("Enter first number :"))
second = int(input("Enter second number :"))
third = int(input("Enter third number :"))
forth = int(input("Enter forth number :"))

def num():
    a=max(first,second,third,forth)
    print(a)
num()'''

# Write a python program to sum all the numbers in a list.
'''n = [2, 3, 5, 7]
def num(numbers):
    product = 0
    for num in numbers:
        product = product+num
    return product
a = num(n)
print(f"{n} is: {a}")'''

#  Write a python program to multiply all the numbers in a list.
'''n = [2, 3, 5, 7]
def num(numbers):
    product = 1
    for num in numbers:
        product *= num
    return product
a = num(n)
print(f"{n} is: {a}")'''

# Write a python program to create a function to check whether a number falls in a given range.
'''n = int(input("Enter a Number : "))
def ad():
    if(n>0 and n<=10):
        print("Number Between  0 and 10 ")
    elif(n>10 and n<=20):
        print("Number Between  10 and 20 ")
    elif(n>20 and n<=30):
        print("Number Between  20 and 30 ")
    elif(n>30 and n<=40):
        print("Number Between  30 and 40 ")
    elif(n>40 and n<=50):
        print("Number Between  40 and 50 ")
    elif(n>50 and n<=60):
        print("Number Between  50 and 60 ")
    elif(n>60 and n<=70):
        print("Number Between  60 and 70 ")
    elif(n>70 and n<=80):
        print("Number Between  70 and 80 ")
    elif(n>80 and n<=90):
        print("Number Between  80 and 90 ")
    elif(n>90 and n<=100):
        print("Number Between  90 and 100 ")
    else:
        print("Enter Between 0 and 100 ")  
ad()'''

# 10 Write a python program to create a function to check whether a given number is even or odd.
'''num = int(input("Enter a Number : "))
def number (num):
    if (num==0):
        print("Zero ")
    elif(num%2==0):
        print("Even")
    else:
        print("Odd")
number(num)'''