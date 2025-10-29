#Task57: Display names of the students with highest and lowest marks


file1 = open("../New Names.txt", "r")
file2 = open("../MarkStore.txt", "r")
highest = file2.readline()
smallest = file2.readline()
HName = file1.readline()
SName = file1.readline()
x = file2.readline()
y= file1.readline()
while len(x) > 0:
    if x > highest:
        highest = x
        HName = y
    if x < smallest:
        smallest = x
        SName = y
    x = file2.readline()
    y = file1.readline()
print("The highest marks are ",highest,"And the name of student is",HName)
print("The lowest marks are ",smallest,"And the name of student is",SName)
file1.close()
file2.close()


