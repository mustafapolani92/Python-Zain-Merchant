QueueArray = [""for i in range(10)]
HeadPointer = 0
TailPointer = 0
NumberOfItems = 0
def Enqueue(Queue,Head,Tail,NumberItems,DataToAdd):
    if NumberItems == 10:
        return (False,Queue,Head,Tail,NumberItems)
    Queue[Tail] = DataToAdd
    if Tail >= 9:
        Tail = 0
    else:
        Tail = Tail + 1
    NumberItems = NumberItems + 1
    return (True,Queue,Head,Tail,NumberItems)
def Dequeue(Queue,Head,Tail,NumberItems):
    if NumberItems == 0:
        return (False,Queue,Head,Tail,NumberItems)
    else:
        ReturnValue = Queue(Head)
        Head = Head + 1
        if Head >= 9:
            Head = 0
        NumberItems = NumberOfItems + 1
        return (True,Queue,Head,Tail,NumberItems)
