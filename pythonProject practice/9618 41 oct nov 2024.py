# class Horse():
#     # PRIVATE Name: STRING
#     # PRIVATE MaxFenceHeight: INTEGER
#     # PRIVATE PercentageSuccess: INTEGER
#     def __init__(self,NameP,MaxFenceHeightP,PercentageSuccessP):
#         self.__Name = NameP
#         self.__MaxFenceHeight = MaxFenceHeightP
#         self.__PercentageSuccess = PercentageSuccessP
#
#     def GetName(self):
#         return self.__Name
#
#     def GetMaxFenceHeight(self):
#         return self.__MaxFenceHeight
#
#     def Success(self,HeightP,RiskP):
#         successPercentage = 0.0
#         if HeightP > self.__MaxFenceHeight:
#             successPercentage = self.__PercentageSuccess * 0.2
#         elif HeightP < self.__MaxFenceHeight:
#             if RiskP == 1:
#                 successPercentage = self.__PercentageSuccess * 1
#             elif RiskP == 2:
#                 successPercentage = self.__PercentageSuccess * 0.9
#             elif RiskP == 3:
#                 successPercentage = self.__PercentageSuccess * 0.8
#             elif RiskP == 4:
#                 successPercentage = self.__PercentageSuccess * 0.7
#             elif RiskP == 5:
#                 successPercentage = self.__PercentageSuccess * 0.6
#         return float(successPercentage)
#
# Horses = [Horse("",0,0) for i in range(2)]
# Horses[0] = Horse("Beauty",150,72)
# Horses[1] = Horse("Jet",160,65)
# for i in range(2):
#     print("Horse", i+1, "name is",Horses[i].GetName())
#
# class Fence():
#     # PRIVATE Height : INTEGER
#     # PRIVATE Risk : INTEGER
#     def __init__(self,HeightP,RiskP):
#         self.__Height = HeightP
#         self.__Risk = RiskP
#     def GetHeight(self):
#         return self.__Height
#     def GetRisk(self):
#         return self.__Risk
#
# Course = [Fence(0,0) for i in range(4)]
# for i in range(4):
#    print("Enter details for fence", i+1 ,": ")
#    Height = int(input("Enter Height between 70 and 180 inclusive: "))
#    Risk = int(input("Enter Risk between 1 and 5 inclusive: "))
#    while Height < 70 or Height > 180 or Risk < 1 or Risk>5:
#        print("Enter again details for fence", i + 1, ": ")
#        Height = int(input("Enter Height between 70 and 180 inclusive: "))
#        Risk = int(input("Enter Risk between 1 and 5 inclusive: "))
#    x = Fence(Height,Risk)
#    Course[i] = x
#
# for x in range(2):
#    z = 0
#    for i in range(4):
#      h = Horses[x].Success(Course[i].GetHeight(),Course[i].GetRisk())
#      z = z+h
#      print("The horse",Horses[x].GetName(),"at Fence",i+1,"has a ",h,"% chance of success")
#    z = z/4
#    print("The horse",Horses[x].GetName(), "has an average" , z,"% chance of jumping over all four fences.")
from tkinter.constants import CURRENT

global FirstEmpty
global FirstNode
LinkedList = [[-1 for col in range(2)]for row in range(20)]
for row in range(20):
    LinkedList[row][1] = row + 1
FirstEmpty = 0
FirstNode = -1
def InsertData():
    global LinkedList,FirstNode,FirstEmpty
    for i in range(5):
        Data = int(input("Enter a number: "))
        if FirstEmpty != -1:
            NewNode = FirstEmpty
            LinkedList[NewNode][0] = Data
            FirstEmpty = LinkedList[FirstEmpty][1]
            currentNode = FirstNode
            PreviousNode = -1
            while currentNode != -1:
                PreviousNode = currentNode
                currentNode = LinkedList[currentNode][1]

            LinkedList[NewNode][1] = FirstNode
            FirstNode = NewNode

def OutputLinkedList():
    currentNode = FirstNode
    while currentNode != -1:
        print(LinkedList[currentNode][0])
        currentNode = LinkedList[currentNode][1]

InsertData()
OutputLinkedList()

def RemoveData(Data):
    global FirstNode,LinkedList,FirstEmpty
    PreviousNode = -1
    currentNode = FirstNode
    while currentNode != -1 and LinkedList[currentNode][0] != Data:
        PreviousNode = currentNode
        currentNode = LinkedList[currentNode][1]
    if currentNode != -1:
        if currentNode == FirstNode:
            FirstNode = LinkedList[FirstNode][1]
        else:
            LinkedList[PreviousNode][1] = LinkedList[currentNode][1]
    # LinkedList[currentNode][0] = -1
    LinkedList[currentNode][1] = FirstEmpty
    FirstEmpty = currentNode

RemoveData(5)
print("After")
OutputLinkedList()














