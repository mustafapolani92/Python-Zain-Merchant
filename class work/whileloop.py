print("Code number 1: ")
myBool = True # flag
line = 1 # integer
while (myBool): # until the condition is true the while will work
    print(line)
    line = line + 1 #var = var + val
    if line == 5:
        myBool= False


print("Code number 2: ")
line = 1
while line < 5: # loop runs till the condition is true
    print(line)
    line = line + 1

Answer = ""
while Answer != "Y":
    Answer = input("Enter Y or N: ")

#Task: ask user for marks as input until -1 is input, output the sum of all the marks.
Mark = int(input("Enter your marks: "))
sum = 0
while Mark != -1:
    sum = sum + Mark
    Mark = int(input("Enter your marks: "))
print(sum)


#Task: ask user for names as input until user enters no, output the total numer of names user has input.
count = 0
Name = input("Enter name : ")
while Name != "no":
    count = count + 1
    Name = input("Enter name : ")
print("Total number of names you have input is", count)

#Task: ask user for total student in class and take input for all students and output the average using while loop.

Total = int(input("Enter total number of students: "))
Count = 0
sum = 0
while Total != Count:
    Student = int(input("Enter marks: "))
    sum = sum + Student
    Count = Count + 1
print("Avg marks is", sum/Total)

#Task: ask user for numbers in range 100-200 inclusive and exit the loop when a number outside the range is input, output the sum of all numbers
Num = int(input("Enter a number between 100-200 inclusive: "))
total = 0

while 100 <= Num <= 200:  # This is the condition for valid input
    total += Num
    Num = int(input("Enter a number between 100-200 inclusive: "))  # Update 'Num' to continue the loop

print("Total sum:", total)












































