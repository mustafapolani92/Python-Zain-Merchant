#Task 9: ask user for total students in class, take input for marks for all students
# output the average, highest and lowest marks

print("loop 11")
TStudent = int(input("How many students are there: "))
marks = int(input("Tell marks for student: "))
highest = marks
lowest = marks
total = marks


for i in range (2,TStudent+1):
     marks= int(input("Tell marks for student: " ))
     total = total + marks
     if marks > highest:
       highest = marks
     elif marks < lowest:
       lowest = marks
print("Highest marks are " , highest, "Lowest marks are " , lowest, "Avg marks of the class is " ,  total / TStudent)