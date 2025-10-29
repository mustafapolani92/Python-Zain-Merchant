def ReadData():
    i = 0
    ArrayString = ["" for i in range(45)]
    File1 = open("Data.txt","r")
    x = File1.readline().strip()
    while len(x) != 0 and i < 45:
        ArrayString[i] = x
        x = File1.readline().strip()
        i = i + 1
    File1.close()
    return ArrayString

def FormatArray(Array):
    str = ""
    for i in range(45):
        str = str + " " + Array[i]
    return str

x = ReadData()
print(FormatArray(x))

def CompareStrings(str1,str2):
    i = 0
    flag = False
    while flag == False:
        if str1[i] < str2[i]:
            flag = True
            return 1
        elif str1[i]>str2[i]:
            flag = True
            return 2
        else:
            i = i+1


def Bubble(Array):
    for i in range(len(Array)-1):
        for j in range(len(Array)-1-i):
            x = CompareStrings(Array[j],Array[j+1])
            if x == 2:
                temp = Array[j]
                Array[j] = Array[j+1]
                Array[j+1] = temp
    return Array

h = Bubble(x)
print(FormatArray(h))