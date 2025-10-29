#Task28


from random import randint
for i in range(3):
    Sum = randint(1,6)+ randint(1,6)
    print(Sum)
    if Sum == 7:
        print("Lucky7")
    elif Sum > 7:
        print("7up")
    else :
        print("7down")