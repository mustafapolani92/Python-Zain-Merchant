#TASK11:

symbolchar = input("Enter your Fish symbol: ")
size = int(input("Enter your Fish size: "))

for i in range(1, size + 1):
     # Print leading spaces
     for x in range(size - i):
         print(" ", end="")
     # Print the symbols
     for y in range((i * 2)-1):
        print(symbolchar, end="")

     print()

for i in range(size-1,1,-1):
     # Print leading spaces
    for x in range(size - i):
        print(" ", end="")
    # Print the symbols
    for y in range((i * 2)-1):
        print(symbolchar, end="")
    print()

for i in range(1, size + 1):
    # Print leading spaces
    for x in range(size - i):
        print(" ", end="")
    # Print the symbols
    for y in range((i * 2)-1):
        print(symbolchar, end="")

    print()
