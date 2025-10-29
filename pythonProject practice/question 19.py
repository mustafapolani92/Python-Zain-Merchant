ArrayNodes = [[-1 for col in range(3)]for row in range(20)]
ArrayNodes[0][0] = 1
ArrayNodes[0][1] = 20
ArrayNodes[0][2] = 5
ArrayNodes[1][0] = 2
ArrayNodes[1][1] = 15
ArrayNodes[2][1] = 3
ArrayNodes[2][2] = 3
ArrayNodes[3][1] = 9
ArrayNodes[3][2] = 4
ArrayNodes[4][1] = 10
ArrayNodes[5][1] = 58
FreeNode = 6
RootPointer = 0


def SearchValue(Root,ValueToFInd):
    global ArrayNodes
    if Root == -1:
        return -1

    elif ArrayNodes[Root][1] == ValueToFInd:
            return Root
    elif ArrayNodes[Root][1] == -1:
            return -1
    if ArrayNodes[Root][1] > ValueToFInd:
        return SearchValue(ArrayNodes[Root][0],ValueToFInd)
    if ArrayNodes[Root][1] < ValueToFInd:
        return SearchValue(ArrayNodes[Root][2],ValueToFInd)

def PostOrder(rootNode):
        global ArrayNodes
        if ArrayNodes[rootNode][0] != -1:
              PostOrder(ArrayNodes[rootNode][0])
        if ArrayNodes[rootNode][2] != -1:
              PostOrder(ArrayNodes[rootNode][2])
        print(ArrayNodes[rootNode][1])

x = SearchValue(0,15)
if x == -1:
    print("Index not found")
else:
    print("Index value found")
PostOrder(RootPointer)


