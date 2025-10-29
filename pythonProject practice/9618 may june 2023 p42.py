# #Q1:
# global Animals #array of length 10 items
# Animals = ["horse","lion","rabbit","mouse","bird","deer","whale","elephant","kangaroo","tiger"]
# def SortDescending():
#     ArrayLength = len(Animals)
#     for x in range(ArrayLength - 1):
#         for y in range(ArrayLength-x-1):
#             if Animals[y][:1] < Animals[y+1][:1]:
#                 temp = Animals[y]
#                 Animals[y] = Animals[y + 1]
#                 Animals[y + 1] = temp
# SortDescending()
# for i in range(len(Animals)):
#     print(Animals[i])
from queue import Queue

from unicodedata import numeric


#Q2

class SaleData:
    def __init__(self,saleP,QuantityP):
        self.__Sale = saleP
        self.__Quantity = QuantityP

    def GetSale(self):
        return self.__Sale
    def GetQuantity(self):
        return self.__Quantity
global CircularQueue
CircularQueue = [SaleData("",0)for i in range(5)]
global Head
global Tail
global NumberOfItems
for i in range(len(CircularQueue)):
    CircularQueue[i] = SaleData("", -1)
Head = 0
Tail = 0
NumberOfItems = 0

def Enqueue(record):
    global Tail
    global NumberOfItems
    if NumberOfItems != 5:
        CircularQueue[Tail] = record
        if Tail == 4:
            Tail = 0
        else:
            Tail = Tail + 1
        NumberOfItems = NumberOfItems + 1
        return 1
    else:
        return -1

# def Dequeue():
#     global Head
#     global NumberOfItems
#     if NumberOfItems == 0:
#         return "-1"
#     else:
#         recordRemoved = CircularQueue[Head]
#         NumberOfItems = NumberOfItems - 1
#         if Head == 4:
#             Head = 0
#         else:
#             Head = Head + 1
#         return recordRemoved
# def EnterRecord():
#
#      ID = input("Enter an id: ")
#      quantity = input("Enter an quantity: ")
#      Record1 = SaleData(ID,quantity)
#      x = Enqueue(Record1)
#      if x == 1:
#        print("Stored")
#      else:
#        print("Full")
# EnterRecord()
# EnterRecord()
# EnterRecord()
# EnterRecord()
# EnterRecord()
# EnterRecord()
#
# x = Dequeue()
# if x == "-1":
#     print("Error Circular queue is empty")
# else:
#     print(x.GetSale(),x.GetQuantity())
# EnterRecord()
# for i in range(len(CircularQueue)):
#     print(CircularQueue[i].GetSale(),CircularQueue[i].GetQuantity())




#Q3
class Employee():
    # PRIVATE HourlyPay : REAL
    # PRIVATE EmployeeNumber : STRING
    # PRIVATE JobTitle : STRING
    # PRIVATE PayYear2022 : ARRAY[0:51] OF REAL
    def __init__(self,HourlyPayP,EmployeeNumberP,JobTitleP):
        self.__HourlyPay = HourlyPayP
        self.__EmployeeNumber = EmployeeNumberP
        self.__JobTitle = JobTitleP
        self.__PayYear2022 = [0.0 for i in range(52)]

    def GetEmployeeNumber(self):
        return self.__EmployeeNumber

    def SetPay(self,WeekNumP,NumHoursP):
        pay = self.__HourlyPay * NumHoursP
        self.__PayYear2022[WeekNumP-1] = pay
    def GetTotalPay(self):
        sum = 0
        for i in range(52):
            sum = sum + self.__PayYear2022[i]
        return sum
class Manager(Employee):
    def __init__(self,HourlyPayP,EmployeeNumberP,JobTitleP,BonusValueP):
        super().__init__(HourlyPayP,EmployeeNumberP,JobTitleP)
        self.__BonusValue = BonusValueP

    def SetPay(self,WeekNumP,HoursWorkedP):
        HoursWorkedP = HoursWorkedP + (HoursWorkedP * (self.__BonusValue/100))
        super().SetPay(WeekNumP,HoursWorkedP)

EmployeeArray = [Employee(0.0,"","") for i in range(8)]
x = 0.00
y = ""
Bonus = 0.00
z = ""
h = ""
try:
    File1= open("../Caie Preparation/Employees.txt","r")
    for j in range(8):
       x = float(File1.readline().strip())
       y = (File1.readline().strip())
       z = File1.readline().strip()
       try:
           Bonus = float(z)
           h = File1.readline().strip()
           EmployeeArray[j] = Manager(x,y,h,Bonus)
       except:
           EmployeeArray[j] = Employee(x,y,z)
    File1.close()
except FileNotFoundError:
    print("Error file not found")

def EnterHours():
    try:
        File1 = open("../Caie Preparation/HoursWeek1.txt","r")
        for i in range(8):
            x = File1.readline().strip()
            y = File1.readline().strip()
            for j in range(8):
                if x == EmployeeArray[j].GetEmployeeNumber():
                    EmployeeArray[j].SetPay(1, float(y))
                    break
        File1.close()
    except IOError:
        print("Could not find File")
EnterHours()
for Y in range(0, 8):
  print(EmployeeArray[Y].GetEmployeeNumber(), " ", EmployeeArray[Y].GetTotalPay())