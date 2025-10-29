# PROCEDURES: void functions (does not return a value)
# FUNCTIONS: fruitful functions (returns a value)
#def functionName(parameter1,....):
def inputOddNumber():
    num = 0
    while num % 2 != 1:
        num = int(input("Enter a number: "))
    print("The odd number selected is :",num)

# to call the function write the name off the function
inputOddNumber()


#Task: create a void function that takes a parameter and outputs all even numbers from 1 to that parameter.
def even(end):
    for i in range(1,end+1):
        if  i%2 == 0:
            print(i)
even(10)

def inputOddNumber():
    num = 0
    while num % 2 != 1:
        num = int(input("Enter a number: "))
    return num
var = inputOddNumber()
print(var)

#Task: create a function that takes a number as parameter and returns the sum of all values
#from 1 to that number
def SUM(Num):
    sum = 0
    for i in range(1,Num+1):
        sum = sum + i
    return sum
print(SUM(8))

#Task: make a function that takes two parameters and returns their sum
def ADD(Num1,Num2):
    sum = Num1 + Num2
    return sum
print(ADD(10,15))

#Task: make a function that calls another function that keeps taking input until positive and returns it
#output multiplication table of the number in the first function
def POS():
 num = int(input("Enter your number: "))
 while num < 0:
    num = int(input("Enter your number: "))
 return num

def Multiply(num):
    for i in range (1,11):
        M = i * num
        print(num, "X", i , "=", M)
Multiply(POS())





