class Lesson:
    def __init__(self,t,d,r):
        self.LessonTitle = t
        self.DurationMinutes = d
        self.RequiresLab = r
    def OutputLessonDetails(self):
        print(self.LessonTitle)
        print("Total time in minutes",self.DurationMinutes)
class Assessment:
    def __init__(self,t,m):
        self.AssessmentTitle = t
        self.MaxMarks = m
    def OutputAssesmentDetails(self):
        print(self.AssessmentTitle)
        print("Maximum Marks:",self.MaxMarks)

class Course:
    def __init__(self,t,m):
        self.CourseTitle = t
        self.MaxStudents = m
        self.NumberLessons = 0
        self.CourseLesson = []
        self.CourseAssessment = Assessment
    def AddLesson(self,t,d,r):
        self.NumberLessons = self.NumberLessons + 1
        self.CourseLesson.append(Lesson(t,d,r))
    def AddAssessment(self,t,m):
        self.CourseAssessment = Assessment(t,m)
    def OutputCourseDetails(self):
        print(self.CourseTitle)
        print("Maximum Number:",self.MaxStudents)
        for i in range(self.NumberLessons):
            self.CourseLesson[i].OutputLessonDetails()
myCourse = Course("Computer Science",30)
myCourse.AddLesson("OOP",150,True)
myCourse.AddLesson("Hardware",90,False)
myCourse.AddLesson("Communication",60,False)
myCourse.AddAssessment("Final Exams",75)
myCourse.OutputCourseDetails()

