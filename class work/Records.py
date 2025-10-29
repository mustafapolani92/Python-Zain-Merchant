class CarRecord: # declaring class without other methods
    #All attributes in record are public
    def __init__(self): #constructor
        self.VehicleId = ""
        self.Registration = ""
        self.DateOfRegistration = None
        self.EngineSize = 0
        self.PurchasePrice = 0.00
myCar = CarRecord()
myCar.VehicleID ="ABC"
print(myCar.VehicleID)
