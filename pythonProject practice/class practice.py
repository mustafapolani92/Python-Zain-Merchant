# #INHERITANCE
# class Vehicle:
#     #PRIVATE ID: STRING
#     #PRIVATE MaxSpeed: INTEGER
#     #PRIVATE CurrentSpeed: INTEGER
#     #PRIVATE IncreaseAmount: INTEGER
#     #PRIVATE HorizontalPosition: INTEGER
#     def __init__(self,id,maxspeed,inc1):
#         self.__ID = id
#         self.__MaxSpeed = maxspeed
#         self.__IncreaseAmount = inc1
#         self.__CurrentSpeed = 0
#         self.__HorizontalPosition = 0
#     def GetCurrentSpeed(self):
#         return self.__CurrentSpeed
#     def GetIncreaseAmount(self):
#         return self.__IncreaseAmount
#     def GetHorizontalPosition(self):
#         return self.__HorizontalPosition
#     def GetMaxSpeed(self):
#         return self.__MaxSpeed
#     def SetCurrentSpeed(self,cs):
#         self.__CurrentSpeed = cs
#     def SetHorizontalPosition(self,hp):
#         self.__HorizontalPosition = hp
#     def IncreaseSpeed(self):
#         self.__CurrentSpeed = self.__CurrentSpeed + self.__IncreaseAmount
#         if self.__CurrentSpeed > self.__MaxSpeed:
#             self.__CurrentSpeed = self.__MaxSpeed
#         self.__HorizontalPosition = self.__HorizontalPosition + self.__CurrentSpeed
#     def OutputProcedure(self):
#         print("Current Speed:",self.__CurrentSpeed)
#         print("Current Horizontal Position:",self.__HorizontalPosition)
# class Helicopter(Vehicle): #Inheritance
#     #PRIVATE VerticalPosition : INTEGER
#     #PRIVATE VerticalChange : INTEGER
#     #PRIVATE MaxHeight : INTEGER
#     def __init__(self,id,maxspeed,inc1,VerticalChangeP,MaxHeightP):
#         super().__init__(id,maxspeed,inc1) #Accessing parent parameters #super() means parent class
#         self.__VerticalChange = VerticalChangeP
#         self.__MaxHeight = MaxHeightP
#         self.__VerticalPosition = 0
#
#     def IncreaseSpeed(self):
#         self.__VerticalPosition = self.__VerticalPosition + self.__VerticalChange
#         if self.__VerticalPosition > self.__MaxHeight:
#             self.__VerticalPosition = self.__MaxHeight
#         super().IncreaseSpeed() # call parent class ki Increase Speed
#
#     def OutputProcedure(self):
#         super().OutputProcedure()
#         print("Current Vertical Position",self.__VerticalPosition)
# Car = Vehicle("Tiger",100,20)
# Helicop = Helicopter("Lion",350,40,3,100)
# Car.IncreaseSpeed()
# Car.IncreaseSpeed()
# Car.OutputProcedure()
# Helicop.IncreaseSpeed()
# Helicop.IncreaseSpeed()
# Helicop.OutputProcedure()


#CONTAINMENT
class Card:
    #PRIVATE Number : INTEGER
    #PRIVATE Colour : STRING
    def __init__(self,NumberP,ColourP):
        self.__Colour = ColourP
        self.__Number = NumberP

    def GetNumber(self):
        return self.__Number
    def GetColour(self):
        return self.__Colour

OneRed = Card(1,"red")
TwoRed = Card(2,"red")
ThreeRed = Card(3,"red")
FourRed = Card(4,"red")
FiveRed = Card(5,"red")
OneBlue = Card(1,"Blue")
TwoBlue = Card(2,"Blue")
ThreeBlue = Card(3,"Blue")
FourBlue = Card(4,"Blue")
FiveBlue= Card(5,"Blue")
OneYellow = Card(1,"Yellow")
TwoYellow = Card(2,"Yellow")
ThreeYellow = Card(3,"Yellow")
FourYellow = Card(4,"Yellow")
FiveYellow = Card(5,"Yellow")

class Hand:
    #PRIVATE Cards : Array[0:9] OF Card
    #PRIVATE FirstCard: INTEGER
    #PRIVATE NumberCards: INTEGER
    def __init__(self,card1,card2,card3,card4,card5):
        self.__Cards = [Card(0,"") for i in range(10)]
        self.__Cards[0] = card1
        self.__Cards[1] = card2
        self.__Cards[2] = card3
        self.__Cards[3] = card4
        self.__Cards[4] = card5
        self.__FirstCard = 0
        self.__NumberCards = 5

    def GetCard(self,index):
        return self.__Cards[index]
Player1 = Hand(OneRed,TwoRed,ThreeRed,FourRed,OneYellow)
Player2 = Hand(TwoYellow,ThreeYellow,FourYellow,FiveYellow,OneBlue)

def CalculateValue(PlayerHand):
    PlayerScore = 0
    for i in range(5):
        x = PlayerHand.GetCard(i)
        color = x.GetColour()
        number = x.GetNumber()
        if x == "red":
            PlayerScore = PlayerScore + 5
        elif x == "Blue":
            PlayerScore = PlayerScore + 10
        elif x == "Yellow":
            PlayerScore = PlayerScore + 15
        PlayerScore = PlayerScore + number
    return PlayerScore

p1 = CalculateValue(Player1)
p2 = CalculateValue(Player2)
if p1 > p2:
    print("P1 won because he has a highscore")
elif p1 < p2:
    print("P2 won because he has a highscore")
else:
    print("Game was a draw both player have same card")