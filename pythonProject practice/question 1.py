#a
arrayData = [10,5,6,7,1,12,13,15,21,8]
#bi:
def linearsearch(num):
    flag = False
    i = 0
    while flag == False and i < len(arrayData):
        if arrayData[i] == num:
            flag = True
        else:
            i = i + 1
    return flag
#ii:
num1 = int(input("Enter your number: "))
if linearsearch(num1) == True:
    print("The number you have entered is correct")
else:
    print("The number you have entered is sadly incorrect")

#c:
def bubbleSort():
    for x in range(10):
        for y in range(9):
            if arrayData[y] < arrayData[y+1]:
                temp = arrayData[y]
                arrayData[y] = arrayData[y+1]
                arrayData[y+1] = temp
        


