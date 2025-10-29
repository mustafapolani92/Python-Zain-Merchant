#Task: take 2 number from the user and output their sum and multiplication value
num1 = int(input("Enter your 1st Number: "))
num2 = int(input("Enter your 2nd Number: "))
sum = num1 + num2
multiplication = num1 * num2
print("Sum of two numbers is",sum)
print("Multiplication value of two number is",multiplication)

#take input of name from the user and a lucky number
#output square of lucky number and the name as proper output

Name = input("Enter your name: ")
LuckyNumber = int(input("Enter your Lucky Number: "))
SquareNumber = LuckyNumber ** 2
print("Your name is and",Name,end=" ")
print("Your lucky number is",SquareNumber)