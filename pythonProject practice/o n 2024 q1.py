# from itertools import filterfalse
# from queue import Queue
#
#
# class EventItem():
#     def __init__(self,EventNameP,TypeP,DifficultyP):
#         self.__EventName = EventNameP
#         self.__Type = TypeP
#         self.__Difficulty = DifficultyP
#
#     def GetName(self):
#         return self.__EventName
#
#     def GetDifficulty(self):
#         return self.__Difficulty
#
#     def GetEventType(self):
#         return self.__Type
# Group = [EventItem("","",0)for i in range(5)]
# Group[0] = EventItem("Bridge","jump",3)
# Group[1] = EventItem("Water wade","swim",4)
# Group[2] = EventItem("100 mile run","run",5)
# Group[3] = EventItem("Gridlock","drive",2)
# Group[4] = EventItem("Wall on wall","jump",4)
# class Character():
#     def __init__(self,CharacterNameP,JumpP,SwimP,RunP,DriveP):
#         self.__CharacterName = CharacterNameP
#         self.__Jump = JumpP
#         self.__Swim = SwimP
#         self.__Run = RunP
#         self.__Drive = DriveP
#
#     def GetName(self):
#         return self.__CharacterName
#
#     def CalculateScore(self,TypeP,DifficultyP):
#             if TypeP == "swim":
#                 difference = int(DifficultyP) - int(self.__Swim)
#             elif TypeP == "jump":
#                 difference = int(DifficultyP) - int(self.__Jump)
#             elif TypeP == "run":
#                 difference = int(DifficultyP) - int(self.__Run)
#             else:
#                 difference = int(DifficultyP) - int(self.__Drive)
#
#             if difference == 0:
#                 percentagechance = 100
#             elif difference == 1:
#                 percentagechance = 80
#             elif difference == 2:
#                 percentagechance = 60
#             elif difference == 3:
#                 percentagechance = 40
#             else:
#                 percentagechance = 20
#
#             return percentagechance
#
#
# Tarz = Character("Tarz",5,3,5,1)
# Geni = Character("Geni",2,2,3,4)
# TarzPoints = 0
# GeniPoints = 0
# for i in range(5):
#     x = Tarz.CalculateScore(Group[i].GetEventType(),Group[i].GetDifficulty())
#     y =  Geni.CalculateScore(Group[i].GetEventType(),Group[i].GetDifficulty())
#     if int(x) > int(y):
#         TarzPoints = TarzPoints + 1
#         print("Tarz has won the event in ",Group[i].GetName())
#     elif int(x) < int(y):
#         GeniPoints = GeniPoints + 1
#         print("Geni has won the event in ", Group[i].GetName())
#     elif int(y) == int(x):
#         print("Event was a draw in ",Group[i].GetName())
# if TarzPoints > GeniPoints:
#     print("Tarz have won with total points of",TarzPoints)
# if TarzPoints < GeniPoints:
#     print("Geni have won with total points of",GeniPoints)
# if TarzPoints == GeniPoints:
#     print("It was a draw")
from os import close
#
#
# class Queue:
#     def __init__(self):
#         self.QueueArray = [-1 for i in range(100)]
#         self.HeadPointer = 0
#         self.Tailpointer = 0
#         for i in range(100):
#             self.QueueArray[i] = -1
#
# TheQueue = Queue()
# TheQueue.HeadPointer = -1
# TheQueue.TailPointer = 0
#
#
#
# def Enqueue(TheData):
#     global TheQueue
#     if TheQueue.HeadPointer == -1:
#         TheQueue.QueueArray[TheQueue.Tailpointer] = TheData
#         TheQueue.HeadPointer = 0
#         TheQueue.TailPointer = TheQueue.TailPointer + 1
#         return 1
#     else:
#         if TheQueue.TailPointer > 99:
#             return -1
#         else:
#             TheQueue.QueueArray[TheQueue.TailPointer] = TheData
#             TheQueue.TailPointer = TheQueue.TailPointer+1
#             return 1
# def ReturnAllData():
#     global TheQueue
#     str1 = ""
#     while TheQueue.HeadPointer < 100:
#        x =  TheQueue.QueueArray[TheQueue.HeadPointer]
#        str1 = str1 + "  " + str(x)
#        TheQueue.HeadPointer = TheQueue.HeadPointer + 1
#     return str1
# flag = False
# i = 0
# while flag == False and i < 10:
#    x = int(input("Enter a value: "))
#    add = Enqueue(x)
#    if add == -1:
#       print("Queue is full")
#       flag = True
#    else:
#        print("Item successfully added")
#        i = i + 1
# print(ReturnAllData())


HighScores = [[""for col in range(3)]for row in range(7)]
def ReadData():
 global HighScores
 try:
    File1 = open("HighScoreTable.txt","r")
    for i in range(7):
        x = File1.readline().strip()
        y = File1.readline().strip()
        z = File1.readline().strip()
        HighScores[i][0] = x
        HighScores[i][1] = y
        HighScores[i][2] = z
    File1.close()
    return HighScores
 except FileNotFoundError:
     print("File not found")

def OutputHighScores(Array1):
    for i in range(7):
        print(Array1[i][0],"reached level",Array1[i][1],"with a score of",Array1[i][2])

def SortScores(HighScores):
        Counter = 0
        ArrayLength = len(HighScores)
        for x in range(ArrayLength - 1):
            for y in range(0, ArrayLength - x - 1):
                if int(HighScores[y][1]) < int(HighScores[y + 1][1]):
                  HighScores[y], HighScores[y + 1] = HighScores[y + 1], HighScores[y]
                elif int(HighScores[y][1]) == int(HighScores[y + 1][1]):
                     if int(HighScores[y][2]) < int(HighScores[y + 1][2]):
                        HighScores[y], HighScores[y + 1] = HighScores[y + 1], HighScores[y]
        return HighScores

ReadData()
print("Before: ")
OutputHighScores(HighScores)
SortScores(HighScores)
print("After: ")
OutputHighScores(HighScores)



