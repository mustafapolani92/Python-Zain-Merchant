myNum = 12.345 # float
print(myNum)
print(int(myNum))

strNum = "1234"
var = int(strNum) + 1
print(var)


strNum = "1234.567"
var = float(strNum) + 1.9080
print(var)

# library: random
# function: randint
from random import randint
print(randint(1,100))

#Task: create a program where the user gives in a secret number and computer guesses the number
#output the total tries it takes the computer
Secret = int(input("Enter a secret number between 1-100: "))
guessnumber = randint(1,100)
tries = 1
while Secret != guessnumber:
    guessnumber = randint(1, 100)
    tries = tries + 1
print("Total tries to guess your number = ",tries)
