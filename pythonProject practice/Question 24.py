class Card:
    # self.Number INTEGER
    # self.Colour STRING
    def __init__(self,num,col):
        self.Number = int(num)
        self.Colour = col
    def GetNumber(self):
        return self.Number
    def GetColour(self):
        return self.Colour
CardArray = [Card(0,"") for i in range(30)]
File1 = open("../Caie Preparation/CardValues.txt","r")
x = File1.readline()
y = File1.readline()
h = 0
while len(x)>0 and len(y)>0 and h<30:
    CardArray[h] = Card(x,y)
    x = File1.readline()
    y = File1.readline()
    h = h + 1
File1.close()
# def ChooseCard():