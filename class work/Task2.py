#Task2: take age as input and output if the user is an adult or child or teen.
Age = int(input("Enter your age: "))
if Age >= 18:
    print("Adult")
elif 13<=Age<18:
    print("Teen")
else:
    print("child")