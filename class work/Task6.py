#TASK6:Print a staircase of # of the size defined through input
# user input = 4
#
##
###
####
print("loop 8")
num= int(input("Enter a number: "))
for i in range (1,num+1):
    for x in range (1,i+1):
#end is a parameter in print function
#that changes the new line after the print function
#into any other string defined
# "" yeh joh neeche bane hue isme kuch bhi likho gai woh # kai sath show hoga
       print ("#", end = "")
        #print outputs a new line
    print()
