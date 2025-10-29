#Task51: Create a text file that stores names of the students until user enters 0
NameStore = open("NameFile.txt", "w")
Name = input("Enter name: ")
while Name != "0":
    NameStore.write(Name+"\n")
    Name = input("Enter name: ")


