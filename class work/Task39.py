

Name = input("Enter student name: ")
Total = -1
if Name != "0":
    Total = Total + 1
    while Name != "0":
        Name = input("Enter student name: ")
        Total = Total + 1
    print("There are ",Total,"names")