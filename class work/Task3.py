#Task3: take a number as input and output if the number is even or odd or zero
Num = int(input("Enter your number: "))
if Num == 0:
    print("zero")
elif Num%2 == 1:
    print("Odd")
elif Num % 2 == 0:
    print("Even")
