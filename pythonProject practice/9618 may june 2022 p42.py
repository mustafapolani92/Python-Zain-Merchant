from configparser import MAX_INTERPOLATION_DEPTH
from random import random, randint

# global StackData
# global StackPointer
# StackData = [0 for i in range(10)]
# StackPointer = 0
# def output():
#     for i in range(10):
#         print(StackData[i])
#     print (StackPointer)
# def push(int):
#     global StackPointer,StackData
#     if StackPointer < 10:
#         StackData[StackPointer] = int
#         StackPointer = StackPointer + 1
#         return "TRUE"
#     else:
#         return "FALSE"
#
# for i in range(11):
#     number = int(input("Enter the number you want to add to the stack: "))
#     x = push(number)
#     if x == "TRUE":
#         print("Your chosen number is successfully added ")
#     elif x == "FALSE":
#         print("Sorry the stack is full cannot add the number")
# for i in range(10):
#     print(StackData[i])
#
# def Pop():
#     global StackData,StackPointer
#     if StackPointer == 0:
#         return -1
#     else:
#         x = StackData[StackPointer-1]
#         StackData[StackPointer-1] = 0
#         StackPointer = StackPointer - 1
#         return x
# Pop()
# Pop()
# for i in range(10):
#     if StackData[i] != 0:
#        print(StackData[i])


#Q2:

ArrayData = [[0 for col in range(10)]for row in range(10)]
for col in range(10):
    for row in range(10):
        ArrayData[row][col] = randint(1,100)
ArrayLength = 10
for x in range(ArrayLength):
    for y in range(ArrayLength):
        for z in range(ArrayLength-y-1):
            if ArrayData[x][z] > ArrayData[x][z+1]:
                TempValue = ArrayData[x][z]
                ArrayData[x][z] = ArrayData[x][z+1]
                ArrayData[x][z+1] = TempValue

def Output(ArrayData):
    for row in range(10):
        for col in range(10):
            print(ArrayData[row][col]," ",end="")
        print()

Output(ArrayData)

def BinarySearch(SearchArray,Lower,Upper,SearchValue):
    if Upper >= Lower:
        Mid = (Lower +Upper) // 2
        if SearchArray[0][Mid] == SearchValue:
            return Mid
        elif SearchArray[0][Mid] > SearchValue:
            return BinarySearch(SearchArray,Lower,Mid-1,SearchValue)
        else:
            return BinarySearch(SearchArray,Mid+1,Upper,SearchValue)
    return -1

print(BinarySearch(ArrayData,0,9,15))






