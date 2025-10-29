# class Character():
#     # PRIVATE Name : STRING
#     # PRIVATE XCoordinate : INTEGER
#     # PRIVATE YCoordinate : INTEGER
#     def __init__(self,NameP,XCoordinateP,YCoordinateP):
#         self.__Name = NameP
#         self.__XCoordinate = int(XCoordinateP)
#         self.__YCoordinate = int(YCoordinateP)
#     def GetName(self):
#         return self.__Name
#
#     def GetX(self):
#         return self.__XCoordinate
#
#     def GetY(self):
#         return self.__YCoordinate
#
#     def ChangePosition(self,XChange,YChange):
#         self.__XCoordinate = self.__XCoordinate + int(XChange)
#         self.__YCoordinate = self.__YCoordinate + int(YChange)
#
# CharactersArray = [Character("",0,0)for i in range(10)]
# File1 = open("Characters.txt","r")
# for i in range(10):
#     name = File1.readline()
#     xCoordinate = File1.readline()
#     yCoordinate = File1.readline()
#     CharactersArray[i] = Character(name,xCoordinate,yCoordinate)
#
# flag = False
# while flag == False:
#     Ch1 = input("Enter Character Name: ")
#     for i in range(10):
#         if CharactersArray[i].GetName() == Ch1:
#             flag = True
#             indexposition = i
#
# letter1 = input("Enter a letter A,W,S or D: ")
# while letter1 != "A" and letter1 != "W" and letter1 != "S" and letter1 != "D":
#     letter1 = input("Enter a letter A,W,S or D: ")
# if letter1 == "A":
#     CharactersArray[indexposition].ChangePosition(-1,0)
# elif letter1 == "W":
#     CharactersArray[indexposition].ChangePosition(0, 1)
# elif letter1 == "S":
#     CharactersArray[indexposition].ChangePosition(0, -1)
# elif letter1 == "D":
#     CharactersArray[indexposition].ChangePosition(1, 0)
#
# print(Ch1,"has changed coordinate to X = ",str(CharactersArray[indexposition].GetX()))


class Character():
    # PRIVATE Name : STRING
    # PRIVATE XCoordinate : INTEGER
    # PRIVATE YCoordinate : INTEGER
    def __init__(self,NameP,XCoordinateP,YCoordinateP):
        self.__Name = NameP
        self.__XCoordinate = int(XCoordinateP)
        self.__YCoordinate = int(YCoordinateP)

    def GetName(self):
        return self.__Name

    def GetX(self):
        return self.__XCoordinate

    def GetY(self):
        return self.__YCoordinate

    def ChangePosition(self,XChange,YChange):
        self.__XCoordinate = self.__XCoordinate + int(XChange)
        self.__YCoordinate = self.__YCoordinate + int(YChange)

CharactersArray = [Character("",0,0) for i in range(10)]
File1 = open("../Caie Preparation/Characters.txt","r")
for i in range(10):
    name = File1.readline().strip()
    xCoordinate = File1.readline().strip()
    yCoordinate = File1.readline().strip()
    CharactersArray[i] = Character(name,xCoordinate,yCoordinate)

flag = False
while not flag:
    Ch1 = input("Enter Character Name: ").strip()
    for i in range(10):
        if CharactersArray[i].GetName().strip().lower() == Ch1.lower():
            flag = True  # Fixed assignment issue
            indexposition = i
            break
letter1 = input("Enter a letter A,W,S or D: ")
while letter1 != "A" and letter1 != "W" and letter1 != "S" and letter1 != "D":
    letter1 = input("Enter a letter A,W,S or D: ")
if letter1 == "A":
    CharactersArray[indexposition].ChangePosition(-1,0)  # Fixed incorrect reference
elif letter1 == "W":
    CharactersArray[indexposition].ChangePosition(0, 1)  # Fixed incorrect reference
elif letter1 == "S":
    CharactersArray[indexposition].ChangePosition(0, -1)  # Fixed incorrect reference
elif letter1 == "D":
    CharactersArray[indexposition].ChangePosition(1, 0)  # Fixed incorrect reference

print(Ch1, "has changed coordinate to X =", str(CharactersArray[indexposition].GetX()), "Y =",CharactersArray[indexposition].GetY())  # Fixed incorrect reference
