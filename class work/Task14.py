#TASK 14: Take an Integer input and output its binary value


print("Task Number 14: ")
Num = int(input("Enter the Denary value: "))
Str2 = ""
h = ""
if Num == 0:
    print("0")
elif Num < 0 :
    print ("Invalid Input")
else:
    while Num > 0:
        x= Num % 2 # remainder aagya 0 or 1
        Num = Num//2 # to assign a new value to num
        h = h + str(x)
    for i in range(len(h)-1,0,-1):
        Str2 = Str2 + h[i]
    print(Str2)
print("") # Always use this statement at the end of loop if there is no output so the new code runs from new lineprint
