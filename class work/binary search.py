def binarysearch(list,wordsearch):
    found = False
    First = 0
    Last = len(list)-1
    while found == False and First <= Last:
        middle = (First + Last) // 2
        if list[middle] == wordsearch:
            found = True
        elif list[middle] > wordsearch:
            Last = middle - 1
        else:
            First = middle + 1
    if First> Last:
        return -1
    elif found == True:
        return middle
arr = ["A","B","C","D","E","F"]
print(binarysearch(arr,"A"))

