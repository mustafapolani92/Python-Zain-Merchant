Animal = [""for i in range(20)] # 20 elements
Colour = [""for x in range(10)] # 10 elements
AnimalTopPointer = 0
ColourTopPointer = 0
def PushAnimal(DataToPush):
    global AnimalTopPointer
    if AnimalTopPointer == 20:
        return False
    else:
        Animal[AnimalTopPointer] = DataToPush
        AnimalTopPointer = AnimalTopPointer + 1
        return True
def PopAnimal():
    global AnimalTopPointer
    if AnimalTopPointer == 0:
        return ""
    else:
        ReturnData = Animal[AnimalTopPointer - 1]
        AnimalTopPointer = AnimalTopPointer - 1
        return ReturnData
def ReadData():
    try:
        File1 = open("AnimalData.txt","r")
        x = File1.readline().strip()
        while len(x) > 0:
            PushAnimal(x)
            x = File1.readline().strip()
        File1.close()
    except EOFError:
        print("Could not find file")
    try:
        File1 = open("ColourData.txt","r")
        x = File1.readline().strip()
        while len(x) > 0:
            PushColour(x)
            x = File1.readline().strip()
        File1.close()
    except EOFError:
        print("Could not find file")
def PushColour(DataToPush):
    global ColourTopPointer
    if ColourTopPointer == 20:
        return False
    else:
        Colour[ColourTopPointer] = DataToPush
        ColourTopPointer = ColourTopPointer + 1
        return True
def PopColour():
    global ColourTopPointer
    if ColourTopPointer == 0:
        return ""
    else:
        ReturnData = Colour[ColourTopPointer - 1]
        ColourTopPointer = ColourTopPointer - 1
        return ReturnData
def OutputItem():
    x = PopAnimal()
    y = PopColour()
    if y == "":
        PushAnimal(x)
        print("No colour")
    elif x == "":
        PushColour(y)
        print("No animal")
    else:
        print(y,x)
#main program
ReadData()
OutputItem()
OutputItem()
OutputItem()
OutputItem()



