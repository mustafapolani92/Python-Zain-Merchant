from socket import fromfd


nullPointer = -1
maxQueueSize = 5
frontOfQueuePointer = -1
endOfQueuePointer = -1
numberInQueue = 0
queueArray = ["" for i in range(maxQueueSize)]

def addToQueue(newItem):
    global endOfQueuePointer , numberInQueue , frontOfQueuePointer
    if numberInQueue < maxQueueSize:
        endOfQueuePointer = endOfQueuePointer + 1
        if endOfQueuePointer > maxQueueSize - 1:
            endOfQueuePointer = 0
        queueArray[endOfQueuePointer] = newItem
        numberInQueue = numberInQueue + 1
        if numberInQueue == 1:
            frontOfQueuePointer = endOfQueuePointer
def removefromqueue():
    global numberInQueue, frontOfQueuePointer , endOfQueuePointer
    item = ""
    if numberInQueue > 0:
        item = queueArray[frontOfQueuePointer]
        numberInQueue = numberInQueue - 1
        if numberInQueue == 0:
          frontOfQueuePointer = -1
          endOfQueuePointer = -1
          numberInQueue = 0
        else:
            frontOfQueuePointer = frontOfQueuePointer + 1
            if frontOfQueuePointer > maxQueueSize - 1:
                frontOfQueuePointer = 0
    return item
addToQueue("A")
addToQueue("B")
addToQueue("C")
print(queueArray)
print(removefromqueue())
print(removefromqueue())

# class queue:
#     def __init__(self,max):
#         self.__maxQueueSize = max
#         self.__frontOfQueuePointer = -1
#         self.__endOfQueuePointer = -1
#         self.__numberInQueue  = 0
#         self.__queueArray = ["" for i in range(self.__maxQueueSize)]
#     def enqueue(self,newItem):
#         if self.__numberInQueue < self.__maxQueueSize:
#             self.__endOfQueuePointer = (self.__endOfQueuePointer + 1) % self.__maxQueueSize
#             self.__queueArray[self.__endOfQueuePointer] = newItem
#             self.__numberInQueue = self.__numberInQueue +  1
#             if self.__numberInQueue == 1:
#                 self.__frontOfQueuePointer = self.__endOfQueuePointer
#     def dequeue(self):
#         item = ""
#         if self.__numberInQueue > 0:
#             item = self.__queueArray[self.__frontOfQueuePointer]
#             self.__numberInQueue = self.__numberInQueue - 1
#             if self.__numberInQueue == 0:
#                 self.__frontOfQueuePointer = -1
#                 self.__endOfQueuePointer = -1
#                 self.__numberInQueue = 0
#             else:
#                 self.__frontOfQueuePointer = (self.__frontOfQueuePointer + 1) % self.__maxQueueSize
#         return item
# myqueue = queue(5)
# myqueue.enqueue("A")
# myqueue.enqueue("B")
# print(myqueue.dequeue())
# print(myqueue.dequeue())
