global Queue
global HeadPointer
global TailPointer
Queue = [0 for i in range(100)]
HeadPointer = 0
TailPointer = 0
def Enqueue(int1):
    global HeadPointer,TailPointer
    if TailPointer == 100:
        return False
    else:
        Queue[TailPointer] = int1
        TailPointer = TailPointer + 1
        return True

flag = True
i = 1
while flag == True and i <= 20:
    x = Enqueue(i)
    if x == True:
        flag = True
    else:
        flag = False
    i = i+1
if flag == True:
    print("Successful")
else:
    print("Unsuccessful")

def RecursiveOutput(Start):
    if (Start == 0):
        return Queue[Start]
    else:
      return Queue[Start] + RecursiveOutput(Start-1)
print(RecursiveOutput(TailPointer-1))