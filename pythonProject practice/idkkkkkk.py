StackVowel = ["0" for i in range(100)]
StackConsonant = ["0" for x in range(100)]
VowelTop = 0
ConsonantTop = 0

def PushData(letter):
    global VowelTop
    global ConsonantTop
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        if VowelTop > 99:
            print("Vowel Stack is full")
        else:
            StackVowel[VowelTop] = letter
            VowelTop = VowelTop  + 1
    else:
        if ConsonantTop > 99:
            print("Consonant Stack is full")
        else:
            StackConsonant[ConsonantTop] = letter
            ConsonantTop = ConsonantTop  + 1

def ReadData():
    try:
        File1 = open("StackData.txt", "r")
        for i in range(100):
            x = File1.readline().strip()
            PushData(x)
        File1.close()
    except FileNotFoundError:
        print("File not found")

def PopVowel():
    global VowelTop
    if VowelTop == 0:
        return "No data"
    else:
        VowelTop = VowelTop - 1
        data = StackVowel[VowelTop]
        return data

def PopConsonant():
    global ConsonantTop
    if ConsonantTop == 0:
        return "No data"
    else:
        ConsonantTop = ConsonantTop - 1
        data = StackConsonant[ConsonantTop]
        return data

ReadData()
print(StackConsonant)
print(StackVowel)
str = ""
for i in range(5):
    choice = input("Enter vowel or consonant: ").lower()
    while choice != "vowel" and choice != "consonant":
        choice = input("Enter vowel or consonant: ").lower()
    if choice == "vowel":
        x = PopVowel()
        str = str + x
    elif choice == "consonant":
        x = PopConsonant()
        str = str + x
print(str)



