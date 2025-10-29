class Horse:
    def __init__(self,NameP,MaxFenceHeightP,PercentageSuccessP):
        self.__Name = NameP
        self.__MaxFenceHeight = MaxFenceHeightP
        self.__PercentageSuccess = PercentageSuccessP

    def GetName(self):
        return self.__Name

    def GetMaxFenceHeight(self):
        return self.__MaxFenceHeight

    def Success(self,Height,Risk):
        if Height > self.__MaxFenceHeight:
            success1 = self.__PercentageSuccess * 0.2
        elif Height < self.__MaxFenceHeight:
            if Risk == 5:
                success1 = self.__PercentageSuccess * 0.6
            elif Risk == 4:
                success1 = self.__PercentageSuccess * 0.7
            elif Risk == 3:
                success1 = self.__PercentageSuccess * 0.8
            elif Risk == 2:
                success1 = self.__PercentageSuccess * 0.9
            elif Risk == 1:
                success1 = self.__PercentageSuccess
        return success1

Horses = [Horse("",0,0) for i in range(2)]
Horses[0] = Horse("Beauty",150,72)
Horses[1] = Horse("Jet",160,65)
print(Horses[0].GetName())
print(Horses[1].GetName())

class Fence():
    def __init__(self,HeightP,RiskP):
        self.__Height = HeightP
        self.__Risk = RiskP

    def GetHeight(self):
        return self.__Height

    def GetRisk(self):
        return self.__Risk
Course = [Fence(0,0) for i in range(4)]
for i in range(4):
    Height = int(input("Enter height between 70 and 180: "))
    while Height < 70 or Height>180:
        Height = int(input("Enter height again between 70 and 180: "))
    Risk = int(input("Enter Risk between 1 and 5 inclusive: "))
    while Risk < 1 or Risk >5:
        Risk = int(input("Enter Risk again between 1 and 5 inclusive: "))
    Course[i] = Fence(Height,Risk)
    print("Data for Fence successfully added into array")
for j in range(2):
   for i in range(4):
     x = Horses[j].Success(Course[i].GetHeight(),Course[i].GetRisk())
     Name = Horses[j].GetName()
     print("The Horse",Name,"at Fence",i+1,"has a",x,"% chance of success")

for j in  range(2):
    sum = 0
    for i in range(4):
        x = Horses[j].Success(Course[i].GetHeight(), Course[i].GetRisk())
        sum = sum + x
    Avg = sum / 4
    print("The Horse",Horses[j].GetName(),"has an average",Avg,"% chance of jumping over all four fences")
