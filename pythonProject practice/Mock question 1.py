class ExaminationPaper():
    def __init__(self,CenterNumberP,CandidateNumberP):
        self.__FinalMark = 0
        self.__Grade = "Fail"
        self.__PaperID = CenterNumberP + CandidateNumberP

    def GetFinalMark(self):
        return self.__FinalMark
    def GetGrade(self):
        return self.__Grade
    def GetPaperID(self):
        return self.__PaperID

    def SetFinalMark(self,MarkP):
        if MarkP == int(MarkP):
            if MarkP >= 0 and MarkP <= 90:
                Valid = True
            else:
                Valid = False
        else:
            Valid = False
        if Valid == True:
            self.__FinalMark = MarkP

    def SetGrade(self,DistMark,MeritMark,PassMark):
        if self.__FinalMark >= DistMark:
            self.__Grade = "Distinction"
        elif self.__FinalMark >= MeritMark:
            self.__Grade = "Merit"
        elif self.__FinalMark >= PassMark:
            self.__Grade = "Pass"
        else:
            self.__Grade = "Fail"

CenterNum = input("Enter CenterNumber: ")
CandidateNum = input("Enter Candidate Number: ")
Mark = int(input("Enter Marks: "))
ThisPaper = ExaminationPaper(CenterNum,CandidateNum)
ThisPaper.SetFinalMark(Mark)
ThisPaper.SetGrade(80,70,55)
print(ThisPaper.GetGrade())