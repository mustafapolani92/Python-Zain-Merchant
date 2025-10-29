def insertionSort(list):
    for pointer in range(1,len(list)):
        itemToBeInserted = list[pointer]
        currentItem = pointer - 1
        while (list[currentItem] > itemToBeInserted) and (currentItem > -1):
            list[currentItem + 1] = list[currentItem]
            currentItem = currentItem - 1
        list[currentItem + 1] = itemToBeInserted
    return list
xyz = ["D","C","A","B","E","F"]
print(insertionSort(xyz))

