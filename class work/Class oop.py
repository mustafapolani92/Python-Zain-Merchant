


class Car:
    # __vehicleId : STRING
    # __registration : STRING
    # __dateOfRegistration : DATE
    # __engineSize : INTEGER
    # __purchasePrice : REAL

    # ENCAPSULATION : is a feature of OOP that hides the complexity of class from the users

    # PRIVATE: All attributes will be private
    # Private means that an attribute can not be accessed outside of class
    # __ is used in python to show something is private

    # PUBLIC: All methods (function / procedures) will be public
    # Public means that all methods can be used inside and outside of the class

    # constructor: is a function that creates and initialises all attributes
    # it is a private function that is executed automatically when an object is created
    # self in python is used to refer to the object that is being used
    def __init__(self,id,es):
         self.__vehicleId = id
         self.__registration = ""
         self.__dateOfRegistration = None
         self.__engineSize = es
         self.__purchasePrice = 0.0

    # Methods: Getter, Setter
    # Getter : is a method that returns the value of that attribute
    # getAttributeName(self):
    def getvehicleId(self):
        return self.__vehicleId
    def getregistration(self):
        return self.__registration
    def getdateOfRegistration(self):
        return self.__dateOfRegistration
    def getengineSize(self):
        return self.__engineSize
    def getpurchasePrice(self):
        return self.__purchasePrice

    # Setter : is a method that assigns a value to an attribute
    # def setAttributeName(self,attribute parameter):
    def setregistration(self,r):
        self.__registration = r
    def setdateOfRegistration(self,dor):
        self.__dateOfRegistration = dor
    def setpurchasePrice(self,pp):
        self.__purchasePrice = pp

# CREATE AN OBJECT
#when object is created it calls the constructor of the class automatically
myCar = Car("ABC123",1000)
myCar.setregistration("XYZ123")
myCar.setpurchasePrice(100000)
myCar.setdateOfRegistration("19/11/2024")
print("Vehicle id: ",myCar.getvehicleId())
print("Registration: ",myCar.getregistration())
print("Date of registration: ",myCar.getdateOfRegistration())
print("Purchase Price: ",myCar.getpurchasePrice())
print("Engine Size: ",myCar.getengineSize())
print()


#make a student class that can store values for student id, first name, last name and date of birth
class Student:
    def __init__(self, id ,dob):
        self.__StudentId = id
        self.__FirstName = None
        self.__LastName = None
        self.__DateOfBirth = dob

    def getStudentId(self):
        return self.__StudentId
    def getFirstName(self):
        return self.__FirstName
    def getLastName(self):
        return self.__LastName
    def getDateOfBirth(self):
        return self.__DateOfBirth

    def setFirstName(self,f):
        self.__FirstName = f
    def setLastName(self,l):
        self.__LastName = l
ClassStudent = Student("2376227","10/04/2006")
ClassStudent.setFirstName("Mustafa")
ClassStudent.setLastName("Muhammad Ali")
print("StudentId:",ClassStudent.getStudentId())
print("First Name:",ClassStudent.getFirstName())
print("Last Name:",ClassStudent.getLastName())
print("Date of birth:",ClassStudent.getDateOfBirth())