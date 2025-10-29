from random import randint

Num1 = randint(0,10)
Num2 = randint(0,10)

Tries = 1
while Num1 != Num2:
    Tries = Tries + 1
    Num1 = randint(0, 10)
    Num2 = randint(10, 100)
print("Total Tries taken: ",Tries)

















