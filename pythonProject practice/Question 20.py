
class HiddenBox:
    #PRIVATE BoxName : STRING
    #PRIVATE Creator : STRING
    #PRIVATE DateHidden: DATE
    #PRIVATE GameLocation : STRING
    #PRIVATE LastFinds: ARRAY[0:9,0:1] AS STRING
    def __init__(self,BoxNameP,CreatorP,DateHiddenP,GameLocationP):
        self.__BoxName = BoxNameP
        self.__Creator = CreatorP
        self.__DateHidden = DateHiddenP
        self.__GameLocation = [["" for col in range(2)] for row in range(10)]
        self.__LastFinds = False
    def GetBoxName(self):
        return self.__BoxName
    def GetGameLocation(self):
        return self.__GameLocation
TheBoxes = [HiddenBox("","","","") for i in range(10000)]
NumBoxes = 0
def NewBox(TheBoxes):
    global NumBoxes
    Name1 = input("Enter the BoxName: ")
    Creator1 = input("Enter the name of creator of box: ")
    Date1 = input("Enter the date of creation of Box: ")
    GameLocation = input("Enter the location of the box: ")
    TheBoxes[NumBoxes] = HiddenBox(Name1,Creator1,Date1,GameLocation)
    return NumBoxes+1
NumBoxes = NewBox(TheBoxes)
class PuzzleBox(HiddenBox):
    # PRIVATE PuzzleText : STRING
    # PRIVATE Solution : STRING
    def __init__(self,BoxNameP,CreatorP,DateHiddenP,GameLocationP,PuzzleTextP,SolutionP):
        super().__init__(BoxNameP,CreatorP,DateHiddenP,GameLocationP)
        self.__PuzzleText  = PuzzleTextP
        self.__Solution = SolutionP

















