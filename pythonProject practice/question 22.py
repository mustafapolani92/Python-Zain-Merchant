from itertools import count


class Picture:
    #self.Description STRING
    #self.Width INTEGER
    #self.HEight INTEGER
    #self.FrameColour STRING
    def __init__(self,ds,wd,ht,fc):
        self.Description = ds
        self.Width = int(wd)
        self.Height =int(ht)
        self.FrameColour = fc

    def GetDescription(self):
        return self.Description
    def GetHeight(self):
        return self.Height
    def GetWidth(self):
        return self.Width
    def GetColour(self):
        return self.FrameColour

    def SetDescription(self,des):
        self.Description = des
PicArray = [Picture("",0,0,"") for i in range(100)]
count = 0
def ReadData(Array):
    global count
    try:
        file1 = open("../Caie Preparation/Pictures.txt","r")
        x = file1.readline().strip()
        y = file1.readline().strip()
        z = file1.readline().strip()
        h = file1.readline().strip()
        while len(x)>0 and len(h)>0 and count <100:
            Array[count] = Picture(x,y,z,h)
            x = file1.readline().strip()
            y = (file1.readline().strip())
            z = (file1.readline().strip())
            h = file1.readline().strip()
            count = count + 1
        file1.close()
        return count
    except FileNotFoundError:
        return "File Not Found"

ReadData(PicArray)
Colour = input("Enter colour of the frame: ").lower()
Width = int(input("Enter maximum width: "))
Height = int(input("Enter maximum Height: "))
for i in range(100):
    if PicArray[i].GetHeight() <= Height and PicArray[i].GetWidth() <= Width and PicArray[i].GetColour() == Colour:
        print(PicArray[i].GetDescription(),PicArray[i].GetWidth(),PicArray[i].GetHeight())