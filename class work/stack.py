nullpointer = -1
MaxStackSize = 5
stackArray = ["" for i in range(MaxStackSize)]
TopOfStackPointer = nullpointer



def push(NewItem):
    global TopOfStackPointer
    if TopOfStackPointer < MaxStackSize - 1:
        TopOfStackPointer = TopOfStackPointer + 1
        stackArray[TopOfStackPointer] = NewItem

def pop():
    global TopOfStackPointer
    item = ""
    if TopOfStackPointer > nullpointer:
        item = stackArray[TopOfStackPointer]
        TopOfStackPointer = TopOfStackPointer - 1
    return item
push("A")
push("B")
push("C")
push("D")
push("E")
print(stackArray)
print(TopOfStackPointer)
print(pop())
print(pop())
print(pop())



# # with the help of class
#
# class stack:
#      def __init__(self,mss):
#          self.__maxStacksize = mss
#          self.__stackArray = ["" for i in range(self.__maxStacksize)]
#          self.__TopOfStackPointer = -1
#      def push(self,newItem):
#          if self.__TopOfStackPointer < self.__maxStacksize:
#              self.__TopOfStackPointer = self.__TopOfStackPointer + 1
#              self.__stackArray[self.__TopOfStackPointer] = newItem
#      def pop(self):
#          item = ""
#          if self.__TopOfStackPointer > -1:
#              item = self.__stackArray[self.__TopOfStackPointer]
#              self.__TopOfStackPointer = self.__TopOfStackPointer - 1
#          return item
# myStack = stack(5)
# myStack.push("A")
# myStack.push("B")
# print(myStack.pop())
# print(myStack.pop())
