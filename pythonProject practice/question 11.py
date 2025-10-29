global StackData
global StackPointer
StackData = [0 for i in range(10)]
StackPointer = 0
def Output():
    global StackData
    global StackPointer
    print(StackPointer)
    for i in range(10):
        print(StackData[i])
def Push(DataToInsert):
    global StackPointer
    if StackPointer == 10:
        return False
    else:
        StackData[StackPointer] = DataToInsert
        StackPointer = StackPointer + 1
        return True
for i in range(11):
    num1 = int(input("Enter your number: "))
    x = Push(num1)
    if x == True:
        print("Number added successfully")
    else:
        print("Stack is full sorry")
print("Stack Data:")
for i in range(10):
    print(StackData[i])
def Pop():
    global StackPointer
    if StackPointer == 0:
        return -1
    else:
        StackPointer = StackPointer - 1
        x = StackData[StackPointer]
        return x