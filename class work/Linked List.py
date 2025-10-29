
# class ListNode:
#     def __init__(self):
#         self.data = ""
#         self.pointer = -1
#
# nullPointer = -1
# freeListPointer = 0
# startPointer = nullPointer
# linkedList = [ListNode() for i in range(7)]
# for i in range(6):
#     linkedList[i].pointer = i + 1
# linkedList[6].pointer = nullPointer
#
# def insertNode(newItem):
#     global freeListPointer , startPointer
#     if freeListPointer != nullPointer:
#         newNodePointer = freeListPointer
#         linkedList[newNodePointer].data = newItem
#         freeListPointer = linkedList[freeListPointer].pointer
#         thisNodePointer = startPointer
#         previousNodePointer = nullPointer
#         while thisNodePointer != nullPointer and linkedList[thisNodePointer].data < newItem:
#             previousNodePointer = thisNodePointer
#             thisNodePointer = linkedList[thisNodePointer].pointer
#         if thisNodePointer == startPointer:
#             linkedList[newNodePointer].pointer = startPointer
#             startPointer = newNodePointer
#         else:
#             linkedList[newNodePointer].pointer = linkedList[previousNodePointer].pointer
#             linkedList[previousNodePointer].pointer = newNodePointer
#
#
# def outputAllNodes():
#     currentNodePointer = startPointer
#     while currentNodePointer != nullPointer:
#         print(linkedList[currentNodePointer].data)
#         currentNodePointer = linkedList[currentNodePointer].pointer
#
#
# def findNode(dataItem):
#     currentNodePointer = startPointer
#     while currentNodePointer != nullPointer and linkedList[currentNodePointer].data != dataItem:
#         currentNodePointer = linkedList[currentNodePointer].pointer
#     print(currentNodePointer)
# insertNode("D")
# insertNode("K")
# insertNode("A")
# insertNode("G")
# insertNode("Z")
# outputAllNodes()
# findNode("F")


Array = [["" for col in range(2)]for row in range(6)]
for row in range(5):
    Array[row][1] = row + 1
Array[5][1] = -1
freeListPointer = 0
startPointer = -1
nullPointer = -1
def insertNode(newitem):
    global freeListPointer,startPointer
    if freeListPointer != nullPointer:
        newNodePointer = freeListPointer
        Array[newNodePointer][0] = newitem
        freeListPointer = Array[freeListPointer][1]
        thisNodePointer = startPointer
        previousNodePointer = nullPointer
    while thisNodePointer != nullPointer and Array[thisNodePointer][0]<newitem:
        previousNodePointer = thisNodePointer
        thisNodePointer = Array[thisNodePointer][1]
    if thisNodePointer == startPointer:
        Array[newNodePointer][1] = startPointer
        startPointer = newNodePointer
    else:
        Array[newNodePointer][1] = Array[previousNodePointer][1]
        Array[previousNodePointer][1] = newNodePointer

def OutputAllNodes():
    currentNodePointer = startPointer
    while currentNodePointer != nullPointer:
        print(Array[currentNodePointer][0])
        currentNodePointer = Array[currentNodePointer][1]

def findNode(item):
    currentNodePointer = startPointer
    while currentNodePointer != nullPointer and Array[currentNodePointer][0] != item:
        currentNodePointer = Array[currentNodePointer][1]
    print(currentNodePointer)
insertNode("D")
insertNode("K")
insertNode("A")
insertNode("G")
insertNode("Z")
OutputAllNodes()
findNode("F")