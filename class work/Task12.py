#Task 12: Using while loop, ask user for all the marks until
#the user inputs -1, output average

print("Task Number 12: ")
total = 0
count=0
marks = int(input("Enter your marks: "))
count = count + 1
total= total + marks
while marks != -1: #not equals sign
    marks = int(input("Enter your marks: "))
    total = total + marks
    count = count + 1
print ("The avg marks of the class is " , total/count)