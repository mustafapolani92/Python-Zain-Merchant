#TASK13: Take an input and output if the input is prime,



print("Task Number 13: ")
Num = int(input("Enter your number or enter negative number to exit code: "))
if Num == 1 or Num <= 0 :
    print ("Invalid input")
elif Num == 2 or Num == 3: #equals to sign is ==
    print ("The", Num , "is a prime number")
elif Num % 2 != 0 and Num % 3 != 0:
    print("The", Num, "is a prime number")
else:
    while Num >= 0:
       Num = int(input("Enter your number or enter negative number to exit: "))
       if Num == 1:
          print ("Error")
       elif Num == 2 or Num == 3:
          print ("The", Num , "is a prime number")
       elif Num % 2 != 0 and Num % 3 != 0:
          print("The", Num, "is a prime number")

    print ("Invalid input") #if the num is less than 0