from logging import currentframe

LinkedList = [[-1 for col in range(2)]for row in range(20)]
for i in range(19):
    LinkedList[i][1] = i + 1
LinkedList[19][1] = -1
FirstEmpty = 0
FirstNode = -1
def InsertData():
    global LinkedList,FirstEmpty,FirstNode
    flag = False
    i = 0
    while flag == False and i < 5:
        num = int(input("Enter positive integer: "))
        if FirstEmpty != -1:
            NewNode = FirstEmpty
            LinkedList[NewNode][0] = num
            FirstEmpty = LinkedList[FirstEmpty][1]
            current = FirstNode
            Previous = -1
            while current != -1:
                previous = current
                current = LinkedList[current][1]
            LinkedList[NewNode][1] = FirstNode
            FirstNode = NewNode
            i = i + 1
        else:
            flag = True

def OutputLinkedList():
    global FirstNode
    current = FirstNode
    while current != -1:
        print(LinkedList[current][0])
        current = LinkedList[current][1]

InsertData()
OutputLinkedList()

def RemoveData(data):
    global FirstNode,LinkedList,FirstEmpty
    currentNode = FirstNode
    while currentNode != -1 and LinkedList[currentNode][0]!=data:
        previous = currentNode
        currentNode = LinkedList[currentNode][1]
    if currentNode != -1:
        if currentNode == FirstNode:
            FirstNode = LinkedList[FirstNode][1]
        else:
            LinkedList[previous][1] = LinkedList[currentNode][1]
    LinkedList[currentNode][1] = FirstEmpty
    FirstEmpty = currentNode
RemoveData(5)
print("After: ")
OutputLinkedList()