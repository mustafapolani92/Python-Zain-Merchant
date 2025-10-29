# open : modes : read , write and append
# process
# close
# # 3 modes in file:
# # write = w (store,create)
# # read = r
# # append = a
# #open(filename, mode)
# fileHandle = open("Samplefile.txt","w")#creates a file
# fileHandle.write("this is my first line \n")# store data in file , write uses only string values
# fileHandle.write("this is my second line \n")
# fileHandle.close()
# # "\n" is an escape character to change line like Enter on keyboard
#
# fileHandle = open("Samplefile.txt","r")
# textLine = fileHandle.readline().strip() # removes leading and trailing spaces
# print(textLine)
# textLine = fileHandle.readline().strip()
# print(textLine)
# fileHandle.close()
#
# #append
# #adds the text line at the end of file
# fileHandle = open("Samplefile.txt","a")
# fileHandle.write("HELLO CEDAR\n")
# fileHandle.close()
#
#
# # empty space ko hamesha \n store krega tou len will > 0
# fileHandle = open("Samplefile.txt", "r")
# textLine = fileHandle.readline()
# while len(textLine) > 0:
#     print(textLine.strip())
#     textLine = fileHandle.readline()
# fileHandle.close()
#
# #Task: ask user for 10 names of students and store in the file StudentName
# fileHandle = open("StudentName.txt","w")
# for i in range(10):
#     Name= input("Enter name of student: ")
#     fileHandle.write(Name+"\n")
# fileHandle.close()
# #Task: create 2 files; age and phone number and store data taken from user in these files
# ageFile = open("StudentAge.txt","w")
# phoneFile = open("StudentPhone.txt","w")
# for i in range(10):
#     age = input("Enter student age: ")
#     ageFile.write(age+"\n")
#     phone = input("Enter student phone number: ")
#     phoneFile.write(phone+"\n")



