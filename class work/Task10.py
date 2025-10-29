#10: output a pyramid of size defined through input of the symbol
# defined through input
# example: size = 4, symbol = #
   #
  ###
 #####
#######
symbolchar = input("Enter your symbol: ")
size = int(input("Enter your pyramid size: "))

for i in range(1, size + 1):
    # Print leading spaces
    for x in range(size - i):
        print(" ", end="")
    # Print the symbols
    for y in range((i * 2)-1):
        print(symbolchar, end="")

    print()