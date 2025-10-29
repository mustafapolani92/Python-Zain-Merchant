class Character():
    # PRIVATE Name : STRING
    # PRIVATE XPosition : INTEGER
    # PRIVATE YPosition : INTEGER
    def __init__(self,NameP,XPositionP,YPositionP):
        self.__Name = NameP
        self.__XPosition = XPositionP
        self.__YPosition = YPositionP

    def GetXPosition(self):
        return self.__XPosition

    def GetYPosition(self):
        return self.__YPosition

    def SetXPosition(self,XPositionQ):
        self.__XPosition = self.__XPosition + XPositionQ
        if self.__XPosition > 10000:
            self.__XPosition = 10000
        elif self.__XPosition < 0:
            self.__XPosition  = 0

    def SetYPosition(self, YPositionQ):
        self.__YPosition = self.__YPosition + YPositionQ
        if self.__YPosition > 10000:
            self.__YPosition = 10000
        elif self.__YPosition < 0:
            self.__YPosition = 0

    def Move(self,str1):
        if str1 == "up":
            self.__YPosition = self.__YPosition + 10
        elif str1 == "down":
            self.__YPosition = self.__YPosition - 10
        elif str1 == "left":
            self.__XPosition = self.__XPosition - 10
        elif str1 == "right":
            self.__XPosition = self.__XPosition + 10

Jack = Character("Jack",50,50)

class BikeCharacter(Character):
    def __init__(self,NameP,XPositionP,YPositionP):
        super().__init__(NameP,XPositionP,YPositionP)

    def Move(self, str1):
        if str1 == "up":
            super().SetYPosition(20)
        elif str1 == "down":
            super().SetYPosition(-20)
        elif str1 == "left":
            super().SetXPosition(-20)
        elif str1 == "right":
            super().SetXPosition(20)

Karla = BikeCharacter("Karla",100,50)

CharacterSelect1 = input("Enter Character first would like to move: ")
CharacterSelect2 = input("Enter the second Character you would like to move: ")
DirectionMove1 = input("Enter in which direction you need to move Character 1:")
DirectionMove2 = input("Enter in which direction you need to move Character 2:")
if CharacterSelect1 == "karla":
    Karla.Move(DirectionMove1)
    print("Karla new position is X = ",Karla.GetXPosition(),"Y = ",Karla.GetYPosition())
elif CharacterSelect1 == "jack":
    Jack.Move(DirectionMove1)
    print("Jack new position is X = ", Jack.GetXPosition(), "Y = ", Jack.GetYPosition())
if CharacterSelect2 == "karla":
    Karla.Move(DirectionMove2)
    print("Karla new position is X = ",Karla.GetXPosition(),"Y = ",Karla.GetYPosition())
elif CharacterSelect2 == "jack":
    Jack.Move(DirectionMove2)
    print("Jack new position is X = ", Jack.GetXPosition(), "Y = ", Jack.GetYPosition())



