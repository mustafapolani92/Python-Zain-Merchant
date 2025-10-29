

class SaleData:
    def __init__(self,Sid,Quantity):
        self.Saleid = Sid
        self.ItemQuantity = Quantity
CircularQueue = [SaleData for i in range(5)]
global head
global tail
global NumberOfItems
for i in range(5):
    CircularQueue[i] = SaleData("",0)
head = 0
tail = 0
NumberOfItems = 0
def Enqueue(Record):
    global tail , NumberOfItems, head
    if NumberOfItems < 5:
        tail = tail + 1
        if tail == 4:
            tail = 0
        CircularQueue[tail] = Record
        NumberOfItems = NumberOfItems + 1
        if NumberOfItems == 1:
            head = tail
        return 1
    else:
        return -1

def DeQueue():
    global head,tail,NumberOfItems
    item = SaleData("", -1)
    if NumberOfItems > 0:
        item = CircularQueue[head]
        if NumberOfItems == 0:
            head = 0
            tail = 0
        else:
            head = head + 1
            if head > 4:
                head = 0
    return item
def EnterRecord():
    ID = input("Enter your id: ")
    Quantity2 = int(input("Enter Quantity: "))
    x = SaleData(ID,Quantity2)
    z = Enqueue(x)
    if z == -1:
        print("Full")
    else:
        print("Stored")
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
ReturnValue = DeQueue()
if ReturnValue.Saleid == "":
 print("No items")
else:
 print(ReturnValue.Saleid, " ", ReturnValue.ItemQuantity)
EnterRecord()
for i in range(5):
    print(CircularQueue[i].Saleid, "",CircularQueue[i].ItemQuantity)
