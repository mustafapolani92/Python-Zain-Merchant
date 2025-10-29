#TASK5:use the loop to print a formatted multiplication table from 1-10
# for a value input
# user input 5
# 1 x 5 = 5
# 2 x 5 = 10
#...

print ("loop 7")
a= int(input("Enter a number: "))
for i in range (1,11):
    print (i , "X" , a , "=", i * a)