from random import randint


def pixel(Board,Pinc):
    for row in range (5):
        for col in range(5):
            temp = Board[row][col]*(1+(Pinc/100))
            if temp > 255:
                temp = 255
            Board[row][col] = temp
    return Board

Myimage = [ [randint(0,255) for row in range (5)]for col in range(5)]
print(Myimage)
