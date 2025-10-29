
#
# TheData = [20,3,4,8,12,99,4,26,4]
# def InsertionSore(TheData):
#     for count in range(0,len(TheData)):
#         DataToInsert = TheData[count]
#         Inserted = 0
#         NextValue = count - 1
#         while (NextValue >=0 and Inserted != 1):
#             if (DataToInsert < TheData[NextValue]):
#                 TheData[NextValue+1] = TheData[NextValue]
#                 NextValue = NextValue - 1
#                 TheData[NextValue+1] = DataToInsert
#             else:
#                 Inserted = 1
# def printArray(TheData):
#     for i in range(9):
#         print(TheData[i])
#
# print("Unsorted Data: ")
# printArray(TheData)
# InsertionSore(TheData)
# print("Sorted Data: ")
# printArray(TheData)
#
# #ei:
# def sort(TheData):
#     num = int(input(("Enter whole number: ")))
#     flag = False
#     i = 0
#     while flag == False and i < len(TheData):
#         if TheData[i] == num:
#             flag = True
#         else:
#             i = i + 1
#     if flag == True:
#         print("Found")
#     else:
#         print("Not Found")
#
# sort(TheData)





TheData = [20,3,4,8,12,99,4,26,4]
def InsertionSort(TheData):
    for i in range(0,len(TheData)):
        DataToInsert = TheData[i]
        Inserted = 0
        NextValue = i - 1
        while NextValue >= 0 and Inserted != 1:
            if DataToInsert < TheData[NextValue]:
                TheData[NextValue+1] = TheData[NextValue]
                NextValue = NextValue - 1
                TheData[NextValue + 1] = DataToInsert
            else:
                Inserted = 1

def Output(TheData):
    for i in range(len(TheData)):
        print(TheData[i])

print("Before sorting: ")
Output(TheData)
print("After sorting: ")
InsertionSort(TheData)
Output(TheData)


def WholeNumber():
   global TheData
   Num1 = int(input("Enter whole number you want to check: "))
   Flag = False
   for i in range(len(TheData)):
      if Num1 == TheData[i]:
         Flag = True
         break
   if Flag == True:
       print("Found")
       return True
   else:
       print("Not Found")
       return False

WholeNumber()



























