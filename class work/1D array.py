# #Array are called list
# #index starts from 0
# #append
list1 = [] #empty list created
list1.append("Babar Azam")
list1.append("Virat Kohli")
list1.append("Viv Richards")
print(list1)
print(list1[0])
print(list1[1])
print(list1[2])

List2 = ["A","B","C","D"]
print(List2[2])

List3 = [0 for i in range(100)]
List3[1] = 2
List3[0] = 3
print(List3)
for i in range(100):
    List3[i] = i
    print(List3[i])
print(List3)

# #Task: create an array and ask user to enter 10 names in the array.
# Name = []
# for i in range(10):
#     A = input("Enter name: ")
#     Name.append(A)
# print(Name)

# #Task: from above task ask user for a name in the array and output the index of where it was found,or output not found
# Name = []
# for i in range(10):
#     A = input("Enter name: ")
#     Name.append(A)
#
# search = input("Enter the name you want to search: ")
# flag = False
# index = 0
# while flag == False and index < 10:
#     if Name[index] == search:
#         flag = True
#     else:
#         index = index + 1
# if flag == True:
#     print("Name found at",index)
# else:
#     print("Error name not found")



# #Task:create an array to store CS marks for class which has 50 students take input for all marks for students.
#
# Marks = []
# for i in range(50):
#     x = (input("Enter marks for Student: "))
#     Marks.append(x)
# print(Marks)

#Task:from above task calculate class avg , highest and lowest marks
#Task:create an array to store name of all student in class, same index for name as marks.
#Task:output the names of the student which highest and lowest marks
#Task: sort the marks array and accordingly names array from highest marks to lowest marks.
# Marks = []
# Name = []
# total = 0
# for i in range(5):
#     print("Enter marks for Student",i+1,":")
#     x = int(input())
#     print("Enter name for Student", i + 1,":")
#     y = input()
#     Marks.append(x)
#     Name.append(y)
# total = 0
# highest = (Marks[0])
# lowest = (Marks[0])
# Maxname = (Name[0])
# MinName = (Name[0])
# for x in range(5):
#     y = int(Marks[x])
#     total = total + Marks[x]
#     if y > highest:
#         highest = y
#         Maxname = Name[x]
#     if y < lowest:
#         lowest = y
#         MinName = Name[x]
# avg = total /5
# print("Avg of class is",avg)
# print("Highest mark of class is", highest,"And the name of student is",Maxname)
# print("Lowest marks of class is", lowest,"And the name of student is",MinName)
# temp = 0
# temp2 = ""
# for z in range(5):
#     for l in range(4):
#      if Marks[l] < Marks[l+1]:
#         temp = Marks[l]
#         temp2 = Name[l]
#         Marks[l] = Marks[l+1]
#         Name[l] = Name[l+1]
#         Marks[l+1] = temp
#         Name[l+1] = temp2
# print(Marks)
# print(Name)


