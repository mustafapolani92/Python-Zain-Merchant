class Balloon:
    # self.Health INTEGER
    # self.Colour STRING
    # self.DefenceItem STRING
    def __init__(self,Defitem,col):
        self.Health = 100
        self.Colour = col
        self.DefenceItem = Defitem
    def GetDefenceItem(self):
        return self.DefenceItem
    def ChangeHealth(self,int):
        self.Health = self.Health + int
    def CheckHealth(self):
        if self.Health <= 0:
            return True
        else:
            return False
defItem = input("Enter an defence item: ")
colour1 = input("Enter colour: ")
Balloon1 = Balloon(defItem,colour1)

def Defend(Balloon):
    oppStrength = int(input("Enter opponent strength: "))
    Balloon.ChangeHealth(-oppStrength)
    print(Balloon.GetDefenceItem())
    if Balloon.CheckHealth() == True:
        print("No health remaining")
    else:
        print("Health remaining")
    return Balloon
Balloon1 = Defend(Balloon1)
