from random import randint
import pickle

class CarRecord: # declaring class without other methods
    #All attributes in record are public
    def __init__(self): #constructor
        self.VehicleId = ""
        self.Registration = ""
        self.DateOfRegistration = None
        self.EngineSize = 0
        self.PurchasePrice = 0.00
myCars = [CarRecord()for i in range(100)]
for thisCar in myCars:
    thisCar.EngineSize = randint(1000,3000)
    print(thisCar.EngineSize)
fileHandle = open("../carFile.dat", "wb")#write binary
for i in range(100):
    pickle.dump(myCars[i],fileHandle)#pickle.dump(value,file)
fileHandle.close()

readHandle = open("../carFile.dat", "rb")
yourCars = []
moreLines = True
while moreLines:
    try:
       yourCars.append(pickle.load(readHandle))
    except EOFError:
        moreLines = False
readHandle.close()
for i in range(100):
    print(i,":",yourCars[i].EngineSize)


