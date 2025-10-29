Name = ["" for i in range(11)] # global
Score = [0 for x in range(11)] # global
def ReadHighScores():
    global Name,Score
    i = 0
    File1 = open("HighScore.txt","r")
    x = File1.readline().strip()
    y = File1.readline().strip()
    while len(x) != 0 and i < 10:
        Name[i] = x
        Score[i] = y
        i = i + 1
        x = File1.readline().strip()
        y = File1.readline().strip()
    File1.close()

def OutputHighScore():
    print("Player Name   Score")
    for i in range(10):
        print(Name[i],"      ",Score[i])

ReadHighScores()
OutputHighScore()

character = input("Enter 3 digit character: ")
while len(character) != 3:
    character = input("Enter 3 digit character again: ")
score = int(input("Enter score of the player: "))
while score < 1 or score > 100000:
    score = int(input("Enter score of the player again: "))

def newList(NameP,ScoreP):
    global Name,Score
    Name[10] = NameP
    Score[10] = ScoreP
    for i in range(10):
        for j in range(10-i):
           if int(Score[j]) < int(Score[j+1]):
               tempScore = Score[j]
               Score[j] = Score[j+1]
               Score[j+1] = tempScore
               tempName = Name[j]
               Name[j] = Name[j+1]
               Name[j+1] = tempName

newList(character,score)
OutputHighScore()

def WriteTopTen():
    global Name
    global Score
    File1 = open("NewHighScore.txt","w")
    for i in range(10):
        x = Name[i]
        y = Score[i]
        File1.write(x+"\n")
        File1.write(str(y)+"\n")
    File1.close()
WriteTopTen()
File1 = open("NewHighScore.txt","r")
for i in range(10):
    print(File1.readline())

