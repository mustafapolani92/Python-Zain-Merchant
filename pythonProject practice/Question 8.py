from xml.dom import WrongDocumentErr

Names = ["" for i in range(11)]
Score = [0 for x in range(11)]
def ReadHighScores():
    File1 = open("HighScore.txt","r")
    for i in range(10):
        x = File1.readline().strip()
        y = File1.readline().strip()
        Names[i] = x
        Score[i] = y
    File1.close()
def OutputHighScores():
    for i in range(10):
        x = Names[i]
        y = Score[i]
        print(x,y)
print("Before: ")
ReadHighScores()
OutputHighScores()

Name1 = input("Enter Name of 3 characters: ")
while len(Name1) != 3:
    Name1 = input("Enter Name of 3 characters: ")
Score1 = int(input("Enter points between 1 and 10000: "))
while Score1 < 1 and Score1 > 10000:
    Score1 = int(input("Enter points between 1 and 10000: "))

def change(Name,Scores):
    for i in range(10):
        if Scores > int(Score[i]):
            temp1 = Names[i]
            temp2 = int(Score[i])
            Names[i] = Name
            Score[i] = Scores
            Name =  temp1
            Scores = temp2
print("After: ")
change(Name1,Score1)
OutputHighScores()
def WriteTopTen():
    file2 = open("NewHighScore.txt","w")
    for i in range(10):
        x = Names[i]
        y = Score[i]
        file2.write(str(x)+"\n")
        file2.write(str(y)+"\n")
    file2.close()
WriteTopTen()