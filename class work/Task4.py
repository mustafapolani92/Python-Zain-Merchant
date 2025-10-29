# #Task4: take two numbers as input and output which is greater,
# Num1 = int(input("Enter first number: "))
# Num2 = int(input("Enter second number: "))
# if Num1 > Num2:
#     print(Num1,"is greater")
# else:
#     print(Num2,"is greater")
#
# #Task: take two numbers as input and output which is smaller
# Num1 = int(input("Enter first number: "))
# Num2 = int(input("Enter second number: "))
# if Num1 < Num2:
#     print(Num1,"is smaller")
# else:
#     print(Num2,"is smaller")
#
# #Task:take 3 numbers as input and output them in ascending order.
# Num1 = int(input("Enter first number: "))
# Num2 = int(input("Enter second number: "))
# Num3 = int(input("Enter third number: "))
# if Num1 < Num2 and Num1 < Num3:
#     if Num2 < Num3:
#         print(Num1,Num2,Num3)
#     else:
#         print(Num1,Num3,Num2)
# elif Num2 < Num1 and Num2 < Num3:
#     if Num1 < Num3:
#         print(Num2,Num1,Num3)
#     else:
#         print(Num2,Num3,Num1)
# elif Num2 < Num1:
#     print(Num3,Num2,Num1)
# else:
#     print(Num3,Num1,Num2)

#Task: take 3 numbers as input and output sum of all if they are all odd
#otherwise output their avg
Num1 = int(input("Enter first number: "))
Num2 = int(input("Enter second number: "))
Num3 = int(input("Enter third number: "))
if Num1%2 == 1 and Num2%2 == 1 and Num3%2 == 1:
    print(Num1+Num2+Num3)
else:
    print((Num1+Num2+Num3)/3)

#Task:
Grade = input("Enter your grade: ")
if Grade == "A":
    print("Top Grade")
elif Grade == "F" or Grade == "U":
    print("Fail")
elif Grade in ("B","C","D","E"):
    print("Pass")
else:
    print("Invalid Grade")