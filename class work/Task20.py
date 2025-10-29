#Task20: Take a word from the user and check if its palindrome or not



Word = input("Enter your word: ")

if (Word[::-1]) == Word :
     print("Your word is palindrome")
else:
     print("Error")
