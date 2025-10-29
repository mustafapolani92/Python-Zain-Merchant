#Task26
Sum = 0
Avg = 0
from random import randint
for i in range(0,99):
    print(randint(1,6))
    Sum= Sum + (randint(1,6))
Avg = Sum / 100
print("Your avg score is ", Avg)