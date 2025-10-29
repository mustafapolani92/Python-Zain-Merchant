#TASK55: Create Another file that does not have the largest and smallest names from the files in 53
Store = open("../NameFile.txt", "r")
line = Store.readline()
l = len(line)
s = len(line)
largest = line
smallest = line
while len(line) > 0:
    if len(line) > l:
        l = len(line)
        largest = line
    if len(line) < s:
        s = len(line)
        smallest = line
    line = Store.readline()
file = open("../New Names.txt", "w")
file2 = open("../NameFile.txt", "r")
x = file2.readline()
while len(x)>0:
    if x != largest and x != smallest:
        file.write(x)
    x = file2.readline()
file2.close()
file.close()

