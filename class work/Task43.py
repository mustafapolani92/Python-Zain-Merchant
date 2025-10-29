# def twoSum(arr,target):
#     for i in range(len(arr)-1):
#         for j in range(i+1,len(arr)):
#             if arr[i] + arr[j] == target:
#                 return i , j
#     return -1 , -1
# myArr = [1,3,7,11]
# print(twoSum(myArr,10))



def twosum(arr,target):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i] + arr[j] == target:
                return i + 1 , j + 1
myArr = [2,4,5,9]
print(twosum(myArr,13))