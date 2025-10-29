#
# class node:
#  def __init__(self, theData, nextNodeNumber):
#    self.Data = theData
#    self.nextNode = nextNodeNumber
# linkedList = [node(1,1),node(5,4),node(6,7),node(7,-1),node(2,2),node(0,6),
#              node(0,8),node(56,3),node(0,9),node(0,-1)]
# startPointer = 0
# emptyList = 5
# def outputNodes(linkedList, currentPointer):
#  while(currentPointer != -1):
#     print(str(linkedList[currentPointer].Data))
#     currentPointer = linkedList[currentPointer].nextNode
#
#
# def addNode(list,startPointer,emptylist):
#     dataToAdd = (input("Enter the data to add"))
#     if emptylist != -1:
#         NewNodeptr = emptylist
#         list[NewNodeptr].Data = dataToAdd
#         emptylist = list[emptylist].nextNode
#         ThisNodeptr = startPointer
#         PreviousNodeptr = -1
#         while ThisNodeptr != -1:
#             PreviousNodeptr = ThisNodeptr
#             ThisNodeptr = list[ThisNodeptr].nextNode
#         if  ThisNodeptr == startPointer:
#             list[NewNodeptr].nextNode = startPointer
#             startPointer = NewNodeptr
#         else:
#             list[NewNodeptr].nextNode = list[PreviousNodeptr].nextNode
#             list[PreviousNodeptr].nextNode = NewNodeptr
#         return True
#     else:
#         return False
#
# outputNodes(linkedList,startPointer)
# x = addNode(linkedList,0,5)
# if x == True:
#     print("Item added successfully")
# else:
#     print("No empty nodes")
# outputNodes(linkedList,startPointer)



class node():
    def __init__(self,dataP,nextNodeP):
        self.data = dataP
        self.nextNode = nextNodeP

linkedList = [node(0,0) for i in range(10)]
linkedList[0] = node(1,1)
linkedList[1] = node(5,4)
linkedList[2] = node(6,7)
linkedList[3] = node(7,-1)
linkedList[4] = node(2,2)
linkedList[5] = node(0,6)
linkedList[6] = node(0,8)
linkedList[7] = node(56,3)
linkedList[8] = node(0,9)
linkedList[9] = node(0,-1)
startPointer = 0
emptyList = 5
def outputNodes(Array,StartPointer):
    currentNodePointer = StartPointer
    while currentNodePointer != -1:
        print(Array[currentNodePointer].data)
        currentNodePointer = Array[currentNodePointer].nextNode
outputNodes(linkedList,startPointer)

def addNode(linkedlist,startPointer,freelistPointer):
    if freelistPointer != -1:
        data = int(input("Enter the integer value: "))
        NewNodePointer = freelistPointer
        linkedlist[NewNodePointer].data = data
        freelistPointer = linkedlist[freelistPointer].nextNode
        CurrentPointer = startPointer
        PreviousPointer = -1
        while CurrentPointer != -1:
            PreviousPointer = CurrentPointer
            CurrentPointer = linkedlist[CurrentPointer].nextNode
        linkedlist[PreviousPointer].nextNode = freelistPointer

        return True
    else:
        return False

x = addNode(linkedList,startPointer,emptyList)
if x == True:
    print("Item successfully added")
else:
    print("Linked list full")













