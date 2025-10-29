# #DECLARE WordArray : ARRAY[0:97] OF STRING
# NumberWords = 0
# WordArray = []
# def Play():
#     global WordArray, NumberWords
#     Flag = False
#     count = 0
#     print("The first value in the array is", WordArray[0])
#     print("The total number of words that can be made is", NumberWords)
#     TRY = input("Make the word from the above word and make sure the word must be greater than 2 letter: ").lower()
#     while TRY != "no":
#         Flag = False
#         for i in range(1,len(WordArray)):
#             if TRY == WordArray[i]:
#                 Flag = True
#                 WordArray[i] = -1
#                 count = count + 1
#                 break
#         if Flag == True:
#             print("Correct Answer")
#         else:
#             print("Wrong Answer")
#         TRY = input("Make the word from the above word and make sure the word must be greater than 2 letter: ").lower()
#     if TRY == "no":
#         print("The percentage answers of the user entered from the array is",((count/NumberWords) * 100),"%")
#         print("The answers you didnt wrote: ")
#         for i in range(len(WordArray)):
#             if WordArray[i] != -1:
#                 print(WordArray[i])
#
# def ReadWords(FileName):
#     global NumberWords
#     global WordArray
#     File1 = open(FileName,"r")
#     x = File1.readline().strip()
#     while x != "":
#         WordArray.append(x)
#         x = File1.readline().strip()
#         if len(x) != 0:
#             NumberWords = NumberWords + 1
#
#     File1.close()
#     Play()
#
# Enter = input("Enter the name of the file easy,medium or large: ").lower()
# if Enter == "easy":
#     ReadWords("Easy.txt")
# elif Enter == "medium":
#     ReadWords("Medium.txt")
# elif Enter == "hard":
#     ReadWords("Hard.txt")








#Q3



NumberArray = [100,85,644,22,15,8,1]
def RecursiveInsertion(IntegerArray,NumberElements):
    if NumberElements <= 1:
        return IntegerArray
    else:
        RecursiveInsertion(IntegerArray,NumberElements-1)
        LastItem = IntegerArray[NumberElements-1]
        CheckItem = NumberElements - 2
    LoopAgain = True
    if CheckItem < 0 :
        LoopAgain = False
    elif IntegerArray[CheckItem] < LastItem:
        LoopAgain = False
    while LoopAgain:
        IntegerArray[CheckItem+1] = IntegerArray[CheckItem]
        CheckItem = CheckItem - 1
        if CheckItem < 0:
            LoopAgain = False
        elif IntegerArray[CheckItem] <= LastItem:
            LoopAgain = False

    IntegerArray[CheckItem+1] = LastItem
    return IntegerArray

RecursiveInsertion(NumberArray,7)
print("Recursive: ")
for i in range(len(NumberArray)):
    print(NumberArray[i])






