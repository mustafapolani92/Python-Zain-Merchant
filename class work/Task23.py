# #Task 23:
# Word1 = input("Print your sentence: ")
# Word2 = input("Print the word you want to select from the sentence: ")
#
# Count = 0  # Counter for the number of times Word2 appears in Word1
# x = 0  # Pointer for the current index in Word1
#
# # Loop through Word1 to check for matches with Word2
# while x <= len(Word1) - len(Word2):
#     match = True  # Assume we have a match
#     for i in range(len(Word2)):  # Check each character of Word2
#         if Word1[x + i] != Word2[i]:  # If any character doesn't match, set match to False
#             match = False
#
#     if match:
#         Count += 1  # Increment count if a full match is found
#         x += len(Word2)  # Move index forward by the length of Word2 to avoid overlapping matches
#     else:
#         x += 1  # Move index by one to check the next position
#
# print(Count)
#
#
#
#
#
#
#
# ###KHUD BAANAYA LESSGOOOOOOO
# Sentence = input("Enter your sentence: ")
# Word = input("Enter the word you want to search in this sentence: ")
# if len(Sentence)<0 or len(Word)<0:
#     print("Error ")
# x = 0
# Count = 0
# while len(Sentence)>x:
#     Check = ""
#     i = 0
#     while x < len(Sentence) and i < len(Word) and Word[i]==Sentence[x]:
#         match = True
#         Check = Check + Sentence[x]
#         x = x + 1
#         i = i+1
#         if Check == Word:
#             Count = Count + 1
#             i = 0
#     x = x + 1
# print(Count)
#
#
#
#
#
#
#
#
# #Task: Take two inputs and output how many time string 2 appears in string 1
# Sentence = input("Enter your sentence: ")
# Word = input("Enter the word you want to search in this sentence: ")
#
# if len(Sentence) == 0 or len(Word) == 0:
#     print("Error: Sentence or Word cannot be empty.")
#     exit()
#
# x = 0
# Count = 0
#
# for x in range(len(Sentence)):
#     # Check if the word matches starting from the current position
#     if Sentence[x:x + len(Word)] == Word:
#         Count += 1
#         x += len(Word)  # Move past the word to avoid overlapping matches
#     else:
#         x += 1
#
# print("Count of occurrences:", Count)





