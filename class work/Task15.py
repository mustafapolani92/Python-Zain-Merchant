# TASK15:keep taking an input from the user until the number is an armstrong number
# (Assume its a 3 digit value)
# 153 = 1**3 + 5**3 + 3**3


print("Task Number 15: ")

Num = input("Enter any 3 digit number: ")
Dig1 = input("Enter digit 1: ")
Dig2 = input("Enter digit 2: ")
Dig3 = input("Enter digit 3: ")
if Num == Dig1 + Dig2 + Dig3:
   # Turns all  the string into Integer
   SDig1= int(Dig1)
   SDig2= int(Dig2)
   SDig3= int(Dig3)
   SNum= int(Num)
   while SNum != SDig1**3 + SDig2**3 + SDig3**3: #Checking if its Armstrong number or not
       Num = input("Enter any 3 digit number: ")
       Dig1 = input("Enter digit 1: ")
       Dig2 = input("Enter digit 2: ")
       Dig3 = input("Enter digit 3: ")
       if Num == Dig1 + Dig2 + Dig3:
           SDig1 = int(Dig1)
           SDig2 = int(Dig2)
           SDig3 = int(Dig3)
           SNum = int(Num)
   print (Num , "is an Armstrong number")
else:
    print ("Num and Digits are not the same") #TO check whether the num and digits are correctly entered or not
