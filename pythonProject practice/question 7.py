DataArray = [0 for i in range(100)]
def ReadFile():
    File1 = open("IntegerData.txt","r")
    for i in range(100):
        x = File1.readline()
        DataArray[i] = int(x)
def FindValues():
    count = 0
    num1 = int(input("Enter whole number:"))
    while num1 < 1 and num1 > 100:
        num1 = int(input("Enter whole number:"))
    for i in range(len(DataArray)):
        if DataArray[i] == num1:
            count = count + 1
    return count
ReadFile()
y = FindValues()
print("The number you entered occured",y,"times")

def BubbleSort():
    for i in range(len(DataArray)):
        for j in range(len(DataArray)-i-1):
            if DataArray[j]>DataArray[j+1]:
                temp = DataArray[j]
                DataArray[j] = DataArray[j+1]
                DataArray[j+1] = temp
BubbleSort()
print(DataArray)