QueueData = ["" for i in range(20)]
startPointer = -1
EndPointer = -1
Queuex = 0
maxsize = 20
def enque(item):
    global EndPointer,startPointer,Queuex
    if Queuex < maxsize:
        EndPointer = EndPointer + 1
        if EndPointer > maxsize - 1:
            return False
        else:
            QueueData[EndPointer] = item
            Queuex = Queuex + 1
            return True
    if Queuex == 1:
        EndPointer = startPointer
def ReadFile():
    Filename = input("Enter your Filename: ")
    try:
        file1 = open(Filename, "r")
        flag = True
        x = file1.readline().strip()
        while flag == True and len(x) > 0:
            if enque(x) == True:
                flag = True
                x = file1.readline().strip()
            else:
                flag = False
        file1.close()
        if flag == False:
            return 1
        elif flag == True:
            return 2
    except FileNotFoundError:
        return -1

x = ReadFile()
if x == 2:
    print("All items are successfully added")
elif x == 1:
    print("The queue was full")
else:
    print("The text file could not be found")

def Remove():
    global EndPointer,startPointer
    if Queuex > 1:
        item = QueueData[startPointer+1]
        item2 = QueueData[startPointer+2]
        return item + " " + item2
    elif Queuex <= 1:
        return "No Item"
    else:
        startPointer = startPointer + 1

print(Remove())



