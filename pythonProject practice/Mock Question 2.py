
PollData = [-1 for i in range(10)]
CardData = [-1 for x in range(10)]
PollData[0] = 12
PollData[1] = 85
PollData[2] = 52
PollData[3] = 57
PollData[4] = 25
PollData[5] = 11
PollData[6] = 33
PollData[7] = 59
PollData[8] = 56
PollData[9] = 91

CardData[0] = 11
CardData[1] = 12
CardData[2] = 25
CardData[3] = 33
CardData[4] = 52
CardData[5] = 56
CardData[6] = 57
CardData[7] = 59
CardData[8] = 91
CardData[9] = 85
def SortCardData():
 ArraySize = 10
 for pointer in range(1,10):
    ValueToInsert = CardData[pointer]
    HolePosition = pointer - 1
    while HolePosition > 0 and CardData[HolePosition] > ValueToInsert:
        CardData[HolePosition+1] = CardData[HolePosition]
        HolePosition = HolePosition - 1
    CardData[HolePosition+1] = ValueToInsert

def BinarySearch(CardData,SearchValue):
    first = 0
    last = len(CardData)
    found = False
    while first<=last and found == False:
        mid = int(first+last)//2
        if CardData[mid] == SearchValue:
            found = True
        elif int(SearchValue) < CardData[mid]:
            last = mid - 1
        else:
            first = mid + 1
    if found == True:
        print("Value found at ",mid + 1)
    else:
        print("No value Found")
SortCardData()
print(CardData)
Search = int(input("Enter Value to search: "))
BinarySearch(CardData,Search)

