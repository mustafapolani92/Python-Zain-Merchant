# Task 18: Ask user for the word and print each of theletter with its previous letter

Word = input("Enter your Word: ")
for i in range (len(Word)+1):
    print(Word[0:i])
