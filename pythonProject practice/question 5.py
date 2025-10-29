global NumberOfJobs
Jobs = [[""for col in range(2)]for row in range(100)]
def Initialise():
    global  NumberOfJobs
    NumberOfJobs = 0
    for col in range(2):
        for row in range(100):
            Jobs[row][col]  = -1
def AddJob(Jnum,Priority):
    global NumberOfJobs
    if NumberOfJobs == 100:
        print("NotAdded")
    else:
        Jobs[NumberOfJobs] = [Jnum,Priority]
        print("Added")
        NumberOfJobs = NumberOfJobs + 1
def insertionsort():
  for pointer in range(1,NumberOfJobs):
    itemtobeinserted = Jobs[pointer]
    currentitem  = pointer - 1
    while (Jobs[currentitem][1] > itemtobeinserted[1]) and (currentitem >= 0):
        Jobs[currentitem+1] = Jobs[currentitem]
        currentitem = currentitem - 1
        Jobs[currentitem+1] = itemtobeinserted
  return Jobs
def PrintArray():
    for i in range(100):
        if Jobs[i][0] != -1:
            print(Jobs[i][0],"priority",Jobs[i][1])
Initialise()
AddJob(12,10)
AddJob(526,9)
AddJob(33,8)
AddJob(12,9)
AddJob(78,1)
insertionsort()
PrintArray()
