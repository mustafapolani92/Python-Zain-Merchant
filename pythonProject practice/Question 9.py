StackVowel = ["" for i in range(100)]
StackConsonant = ["" for x in range(100)]
#VowelTop INTEGER
#ConsonantTop INTEGER
VowelTop = 0
ConsonantTop = 0
def PushData(letter):
    global VowelTop
    global ConsonantTop
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        if VowelTop < 100:
            StackVowel[VowelTop] = letter
            VowelTop = VowelTop + 1
        else:
            print("Error Vowel stack is full")
    else:
        if ConsonantTop < 100:
            StackConsonant[ConsonantTop] = letter
            ConsonantTop = ConsonantTop + 1
        else:
            print("Error Consonant Stack is full")
def ReadData():
    file1 = open("StackData.txt","r")
    for i in range(100):
        x = file1.readline().strip()
        PushData(x)
    file1.close()
def PopVowel():
    global VowelTop
    if VowelTop >= 1:
        VowelTop = VowelTop - 1
        item = StackVowel[VowelTop]
        return item
    else:
        return "No data"
def PopConsonant():
    global ConsonantTop
    if ConsonantTop >= 1:
        ConsonantTop = ConsonantTop - 1
        item = StackVowel[ConsonantTop]
        return item
    else:
        return "No data"
ReadData()
letters = ""
Flag = False
for x in range(5):
    Flag = False
    while Flag == False:
        letter1 = input("Vowel or consonant").lower()
        if letter1 == "vowel":
          DataAccessed = PopVowel()
          if DataAccessed != "No data":
            letters = letters + DataAccessed
            Flag = True
          else:
            print("No vowels left")
        elif letter1 == "consonant":
           DataAccessed = PopConsonant()
           if DataAccessed != "No data":
             letters = letters + DataAccessed
             Flag = True
           else:
             print("No consonants left")
print(letters)
print(StackConsonant)


