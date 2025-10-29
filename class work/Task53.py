#Task53: Use the file from 51 and add 5 more names
file = open("../NameFile.txt", "a")
for i in range(5):
    line = input("Enter name: ")
    file.write(line+"\n")
file.close()