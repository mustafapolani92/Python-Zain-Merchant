#a:


global arrayTreasure
class TreasureChest:
    # self.__Question : STRING
    # self.__Answer : INTEGER
    # self.__Points : INTEGER
    def __init__(self,qs,an,pt):
        self.Question = qs
        self.Answer = int(an)
        self.Points = int(pt)
    def getQuestion(self):
        return self.Question
    def checkAnswer(self,answerP):
        if int(self.Answer) == answerP:
            return True
        else:
            return False
    def getPoints(self,numAttempts):
        if numAttempts == 1:
            return int(self.Points)
        elif numAttempts == 2:
            return (int(self.Points//2))
        elif numAttempts == 3 or numAttempts == 4:
            return (int(self.Points // 4))
        else:
            return 0

arrayTreasure = [TreasureChest("",0, 0) for i in range(5) ]
def readData():
  try:
   file1 = open("../Caie Preparation/TreasureChestData.txt","r")
   x = file1.readline().strip()
   y = file1.readline().strip()
   z = file1.readline().strip()
   i = 0
   while len(x)>0 and len(y) > 0 and len(z) > 0 and i<5:
       arrayTreasure[i] = TreasureChest(x,y,z)
       x = file1.readline().strip()
       y = file1.readline().strip()
       z = file1.readline().strip()
       i = i + 1

  except FileNotFoundError:
      print("File Not found Sorry")

readData()
choice = int(input("Pick a treasure chest to open"))
if choice > 0 and choice < 6:
 result = False
 attempts = 0
 while result == False:
   answer = int(input(arrayTreasure[choice-1].getQuestion()))
   result = arrayTreasure[choice-1].checkAnswer(answer)
   attempts = attempts + 1
 print(int(arrayTreasure[choice-1].getPoints(attempts)))





















