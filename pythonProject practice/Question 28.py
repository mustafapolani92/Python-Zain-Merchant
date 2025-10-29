from os import close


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

    def SetPay(self,weeknum,hourswork):
        WeekPay = hourswork * self.__HourlyPay
        self.__PayYear2022[weeknum-1] = WeekPay

    def TotalPay(self):
        Total = 0
        for i in range(52):
            Total = Total + self.__PayYear2022[i]
        return Total

class Manager(Employee):
    # PRIVATE BonusValue : REAL
    def __init__(self,HourlyPayP,EmployeeNumberP,JobTitleP,BonusP):
        super().__init__(HourlyPayP,EmployeeNumberP,JobTitleP)
        self.__BonusValue = BonusP

    def SetPay(self,weeknum,hourswork):
        hourswork = hourswork * (1+ self.__BonusValue / 100)
        super().SetPay(weeknum,hourswork)

EmployeeArray = [Employee(0.0,"","") for i in range(8)]
File1 = open("../Caie Preparation/Employees.txt","r")
for i in range(8):
    x = File1.readline().strip()
    y = File1.readline().strip()
    z = File1.readline().strip()
    if z != float:
        EmployeeArray[i] = Employee(x,y,z)
    else:
        h = File1.readline()
        EmployeeArray[i] = Manager(x,y,h,z)
File1.close()
def EnterHours():
   File1 = open("../Caie Preparation/HoursWeek1.txt","r")
   for i in range(8):
      x = File1.readline()
      y = float(File1.readline())
      for h in range(8):
        if x == Employee[h].GetEmployeeNumber():
            Employee[h].SetPay(1, y )
   File1.close()

EnterHours()
Employee.TotalPay()




