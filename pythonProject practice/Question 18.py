ArrayNodes = [[-1 for col in range(3)]for row in range(20)]
RootPointer = -1
FreeNode = 0
def AddNode():
    global ArrayNodes
    global RootPointer
    global FreeNode
    NodeData = int(input("Enter Node Data: "))
    if FreeNode <= 19:
        ArrayNodes[FreeNode][0] = -1
        ArrayNodes[FreeNode][1] = NodeData
        ArrayNodes[FreeNode][2] = -1
        if RootPointer == -1:
            RootPointer = 0
        else:
            PLACED = False
            CurrentNodePointer = RootPointer
            while PLACED == False:
                if NodeData < ArrayNodes[CurrentNodePointer][1]:
                    if ArrayNodes[CurrentNodePointer][0]== -1:
                        ArrayNodes[CurrentNodePointer][0] = FreeNode
                        PLACED = True
                    else:
                        CurrentNodePointer = ArrayNodes[CurrentNodePointer][0]
                elif ArrayNodes[CurrentNodePointer][2]== -1:
                        ArrayNodes[CurrentNodePointer][2] = FreeNode
                        PLACED = True
                else:
                        CurrentNodePointer = ArrayNodes[CurrentNodePointer][2]
        FreeNode = FreeNode + 1
    else:
        print("Tree is full")
    return ArrayNodes, RootPointer, FreeNode
def PrintAll():
  for col in range(3):
   if col == 0:
      print("Left Pointer")
   elif col == 1:
       print("Data")
   else:
       print("Right Pointer")
   for row in range(20):
       print(ArrayNodes[row][col],end="   ")
   print()
for i in range(10):
    AddNode()
PrintAll()