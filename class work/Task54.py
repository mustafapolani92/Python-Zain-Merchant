#Task54: Use the file from task 53 and search for the smallest and largest names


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
print("largest name is ",largest, "And smallest name is ",smallest)
Store.close()

