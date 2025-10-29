#Task7: Print a reverse staircase of # of the size defined through input
# example: 4
####
###
##
#

print ("loop 9")
size = int(input("Enter size: "))


for i in range (size,0,-1): #range(start, end , reverse: _1)
    for x in range (i):
        print("#", end = "")
    print()