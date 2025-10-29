# QueueData = ["" for i in range(20)]
# header = -1
# tailor = 0
# DataCount = 0
# def Enqueue(item):
#     global tailor
#     global header
#     global DataCount
#     if DataCount < 20:
#         QueueData[tailor] = item
#         if tailor >= 20:
#             tailor = 0
#         else:
#             tailor = tailor + 1
#         DataCount = DataCount + 1
#         if tailor == 1:
#             header = 0
#         return True
#     else:
#         return False
#
# def ReadFile():
#     fileName = input("Enter the file name: ")
#     try:
#         File1 = open(fileName,"r")
#         flag = False
#         x = File1.readline().strip()
#         while len(x)!=0 and flag == False:
#             add = Enqueue(x)
#             if add == False:
#                 flag = True
#             x = File1.readline()
#         if flag == False:
#             return 2
#         elif flag == True:
#             return 1
#     except FileNotFoundError:
#         return -1
#
# read = ReadFile()
# if read == 2:
#     print("ALL ITEMS ADDED SUCCESSFULLY")
# elif read == 1:
#     print("Queue was full")
# else:
#     print("File was not found")
#
# def Remove():
#     global DataCount
#     global header
#     str = ""
#     if DataCount < 1:
#         return "No items"
#     else:
#         x = QueueData[header]
#         if header > 20:
#             header = 0
#         else:
#             header = header + 1
#         y = QueueData[header]
#         if header > 20:
#             header = 0
#         else:
#             header = header + 1
#         str = x + y
#         return str
# print(Remove())


# class SaleData:
#     def __init__(self,SaleIDP,QuantityP):
#         self.SaleID = SaleIDP
#         self.Quantity = QuantityP
#
# CircularQueue = [SaleData("",-1)for i in range(5)]
# Head = 0
# Tail = 0
# NumberOfItems = 0
# def Enqueue(record):
#     global Tail,Head,NumberOfItems
#     if NumberOfItems > 4:
#         return -1
#     else:
#         CircularQueue[Tail] = record
#         if Tail >= 4:
#             Tail = 0
#         else:
#             Tail = Tail + 1
#         NumberOfItems = NumberOfItems + 1
#         return 1
#
# def Dequeue():
#     global Head,Tail,NumberOfItems
#     if NumberOfItems == 0:
#         Head = 0
#         Tail = 0
#         return "empty record"
#     else:
#         data = CircularQueue[Head]
#         NumberOfItems = NumberOfItems - 1
#         if Head == 4:
#             Head = 0
#         else:
#             Head = Head + 1
#         return data
# def EnterRecord():
#     id = input("Enter id : ")
#     quantity = int(input("Enter Quantity: "))
#     record = SaleData(id,quantity)
#     x = Enqueue(record)
#     if x == -1:
#         print("FULL")
#     else:
#         print("STORED")
#
# for i in range(6):
#     EnterRecord()
# y = Dequeue()
# if y != "empty record":
#     print(CircularQueue[Head].Quantity)
# else:
#     print("QUEUE EMPTY")
# EnterRecord()
# for i in range(5):
#     print("ID   QUANTITY")
#     print(CircularQueue[i].SaleID,"   ",CircularQueue[i].Quantity)




#
#
#
# Queue = ["" for i in range(50)] #scope Global
# HeadPointer = -1
# TailPointer = 0
#
# def Enqueue(str1):
#     global TailPointer
#     global HeadPointer
#     global Queue
#     if TailPointer > 49:
#         print("Your queue is full")
#     else:
#         Queue[TailPointer]= str1
#         TailPointer = TailPointer + 1
#         if HeadPointer == -1:
#             HeadPointer = 0
#
# def dequeue():
#     global TailPointer,HeadPointer,Queue
#     if HeadPointer == -1 or HeadPointer == TailPointer:
#             print("Queue is already Empty")
#             return "Empty"
#     else:
#             data = Queue[HeadPointer]
#             HeadPointer = HeadPointer + 1
#             return data
#
# def ReadData():
#
#     file1 = open("QueueData.txt","r")
#     x = file1.readline().strip()
#     while len(x) != 0 :
#         Enqueue(x)
#         x = file1.readline().strip()
#     file1.close()
#
# class RecordData:
#     def __init__(self,GameIDP,TotalP):
#         self.GameID = GameIDP
#         self.Total = TotalP
#
# Records = [RecordData("",0)for x in range(50)]
# NumberRecords = 0
# def TotalData():
#     global NumberRecords,Records
#     DataAccessed = dequeue()
#     Flag = False
#     if NumberRecords == 0:
#         Records[NumberRecords].GameID = DataAccessed
#         Records[NumberRecords].Total = 1
#         Flag = True
#         NumberRecords = NumberRecords + 1
#     else:
#         for x in range(NumberRecords):
#             if Records[x].GameID == DataAccessed:
#                 Records[x].Total = Records[x].Total + 1
#                 Flag = True
#     if Flag == False:
#         Records[NumberRecords].GameID= DataAccessed
#         Records[NumberRecords].Total = 1
#         NumberRecords = NumberRecords + 1
#
# def OutputRecords():
#     for i in range(50):
#         print("ID: ",Records[i].GameID,"Total: ",Records[i].Total)
#
#
# ReadData()
# for i in range(50):
#     TotalData()
# OutputRecords()

















Queue = ["" for i in range(50)] #scope Global
HeadPointer = -1
TailPointer = 0

def Enqueue(str1):
    global TailPointer
    global HeadPointer
    global Queue
    if TailPointer > 49:
        print("Your queue is full")
    else:
        Queue[TailPointer] = str1
        TailPointer = TailPointer + 1
        if HeadPointer == -1:
            HeadPointer = 0

def dequeue():
    global TailPointer, HeadPointer, Queue
    if HeadPointer == -1 or HeadPointer == TailPointer:
        print("Queue is already Empty")
        return "Empty"
    else:
        data = Queue[HeadPointer]
        HeadPointer = HeadPointer + 1
        return data

def ReadData():
    i = 0
    file1 = open("QueueData.txt", "r")
    x = file1.readline().strip()
    while len(x) != 0 and i < 50:
        Queue[i] = x
        i = i + 1
        x = file1.readline().strip()  # ← fixed missing parentheses
    file1.close()
    global TailPointer, HeadPointer
    TailPointer = i
    HeadPointer = 0 if i > 0 else -1

class RecordData:
    def __init__(self, GameIDP, TotalP):
        self.GameID = GameIDP
        self.Total = TotalP

Records = [RecordData("", 0) for x in range(50)]
NumberRecords = 0

def TotalData():
    global NumberRecords, Records
    DataAccessed = dequeue()
    if DataAccessed == "Empty":
        return
    Flag = False
    if NumberRecords == 0:
        Records[NumberRecords].GameID = DataAccessed
        Records[NumberRecords].Total = 1
        Flag = True
        NumberRecords = NumberRecords + 1
    else:
        for x in range(NumberRecords):
            if Records[x].GameID == DataAccessed:
                Records[x].Total = Records[x].Total + 1
                Flag = True
    if Flag == False:
        Records[NumberRecords].GameID = DataAccessed
        Records[NumberRecords].Total = 1
        NumberRecords = NumberRecords + 1

def OutputRecords():
    for i in range(50):
        if Records[i].GameID != "":
            print("ID: ", Records[i].GameID, "Total: ", Records[i].Total)

ReadData()
for i in range(50):
    TotalData()
OutputRecords()



