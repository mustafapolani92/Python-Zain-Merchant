

Queue = ["" for i in range(50)]
global HeadPointer
global TailPointer
global QueueCount
QueueCount = 0
HeadPointer = -1
TailPointer = 0


def Enqueue(Str1):
    global HeadPointer, TailPointer, QueueCount
    if QueueCount < 50:
        Queue[TailPointer] = Str1
        QueueCount += 1
        TailPointer = (TailPointer + 1) % 50  # Circular queue logic
        if QueueCount == 1:
            HeadPointer = 0  # Ensure HeadPointer is set correctly
    else:
        print("Error: queue is full")


def Dequeue():
    global HeadPointer, TailPointer, QueueCount
    if QueueCount > 0:
        item = Queue[HeadPointer]
        QueueCount -= 1
        HeadPointer = (HeadPointer + 1) % 50  # Move head in circular manner
        if QueueCount == 0:
            HeadPointer = -1  # Reset when queue is empty
            TailPointer = 0
        return item
    else:
        return "Empty"


def ReadData():
     File1 = open("QueueData.txt", "r")
     x = File1.readline().strip()
     while len(x) != 0:
         Enqueue(x)
         x = File1.readline().strip()
     File1.close()

class RecordData:
    def __init__(self, id, T):
        self.ID = id
        self.Total = T


Records = [RecordData("", 0) for _ in range(50)]  # Corrected initialization
NumberRecords = 0


def TotalData():
    global NumberRecords
    DataAccessed = Dequeue()
    Flag = False
    for i in range(NumberRecords):
        if Records[i].ID == DataAccessed:
            Records[i].Total += 1  # Corrected assignment to increment
            Flag = True
            break

    if not Flag and NumberRecords < 50:
        Records[NumberRecords] = RecordData(DataAccessed, 1)
        NumberRecords += 1


def OutputRecords():
    for i in range(NumberRecords):
        print("ID", Records[i].ID, "Total", Records[i].Total)


ReadData()
while QueueCount > 0:
    TotalData()
OutputRecords()

