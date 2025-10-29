
global DataArray
DataArray = [0 for i in range(25)]# for 25 integer items
File1 = open("Data.txt","r")
for i in range(25):
    x = File1.readline().strip()
    DataArray[i] =int(x)
def PrintArray(Array):
    for i in range(len(Array)):
        print(Array[i],end = " ")
PrintArray(DataArray)
def LinearSearch(Array, DataToFind):
 Count = 0
 for X in range(0, len(Array)):
     if Array[X] == DataToFind:
        Count +=1
 return Count
print()
DataToFind = int(input("Enter a number to find:  "))
while DataToFind < 0 or DataToFind > 100:
 DataToFind = int(input("Enter a number to find:  "))
NumberTimes = LinearSearch(DataArray, DataToFind)
print("The number", DataToFind, "is found", NumberTimes, "times")
