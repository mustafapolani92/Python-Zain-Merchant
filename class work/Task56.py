#Task56: Create a new file to store marks of all the students from file 55.
from random import randint, random

Mark = open("../MarkStore.txt", "w")
file = open("../New Names.txt", "r")
x = file.readline()
while len(x)>0:
    y = input("Enter marks: ")
    Mark.write(y+"\n")
    x = file.readline()
file.close()
Mark.close()
