myString = "Cedar College"
# # #position in string starts from 0
# print(myString[0])
# print(myString[0:4]) #[start: end]
# print(myString[3:7])
# print(myString[:5]) # [:end] by default the start value is 0
# print(myString[:-5]) #returns the character from start to length - value.
# print(myString[5:]) # [start:] by default the end value is length
print(myString[-5:]) # returns the characters from length - start to length
# print(len(myString))
# #
# print(chr(65)) # Converts the ASCII value to ASCII character
# print(ord("A")) # Converts the ASCII character to ASCII value
# #
# print(myString.lower())
# print(myString.upper())
# #
# str2 = "Hello"
# newString = (myString + " " + str2) # + for concat
# print(newString)
#
#
#
# #Task1: take a string as input and output all substrings of size 1 to length.
# String = input("Enter your string: ")
# for i in range(1,len(String)+1):
#    print(String[0:i])
#
# #Task: take a string as input and output the count of number of spaces in it.
# String = input("Enter your string: ")
# count = 0
# for i in range(0,len(String)):
#     if String[i] == " ":
#         count = count + 1
# print("Total spaces in your string is", count)

#Task: take a string as input and output a string without spaces.
String = input("Enter your string: ")
NString = ""
for i in range(0,len(String)):
     if String[i] != " ":
       NString = NString + String[i]
print(NString)












