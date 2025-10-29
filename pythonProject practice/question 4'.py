
from random import randint

DataArray = [[randint(1,100) for col in range(10)]for row in range(10)]
def OutputValues():
    for row in range(10):
        for col in range(10):
            print(DataArray[row][col],end=" ")
        print()
OutputValues()
print()
ArrayLength = 10
for x in range(ArrayLength):
    for y in range(ArrayLength -1):
        for z in range(ArrayLength-y-1):
            if DataArray[x][z] > DataArray[x][z+1]:
                tempValue = DataArray[x][z]
                DataArray[x][z] = DataArray[x][z+1]
                DataArray[x][z+1] = tempValue
OutputValues()

def BinarySearch(SearchArray,Lower,Upper,SearchValue):
    if Upper >= Lower:
        Mid = int(Lower + (Upper-1)) // 2
        if SearchArray[0,Mid] == SearchValue:
            return Mid
        elif SearchValue[0,Mid] > SearchArray:
            return BinarySearch(SearchArray,Lower,Mid - 1,SearchValue)
        else:
            return BinarySearch(SearchArray,Mid + 1,Upper,SearchValue)
    return -1
