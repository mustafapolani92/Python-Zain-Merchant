# BUBBLE SORT
# def sort(myarray):
#     n = len(myarray)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             if myarray[j] > myarray[j+1]:
#                 # Swap elements
#                 temp = myarray[j]
#                 myarray[j] = myarray[j+1]
#                 myarray[j+1] = temp
#
# myarray = [3, 1, 9, 6, 4,16,2,5]
# sort(myarray)
# print(myarray)



def sort(Array):

    for i in range(len(Array)):
        for j in range (len(Array)-1):
          if Array[j]>Array[j+1]:
            temp = Array[j]
            Array[j] = Array[j+1]
            Array[j+1] = temp
Array = [9,7,5,2,6,7,8,4,1,13,77,45,4]
sort(Array)
print(Array)