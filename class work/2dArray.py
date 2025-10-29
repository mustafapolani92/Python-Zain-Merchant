Board = [[0,0,0,0,0,0],
         [0,0,0,0,0,0],
         [0,0,0,0,0,0],
         [0,0,0,0,0,0],
         [0,0,0,0,0,0],
         [0,0,0,0,0,0]]
for row in range(6):
    for col in range(6):
        print(Board[row][col], end = "",)
    print()
print()
# #arrayname = [[initialValue for col in range(TotalCols)] for row in range(TotalRows)]
Board2 = [[2 for row in range (7)]for col in range(6)]
print(Board2)
Board2[2][4] = 4
#to print all in line
for row in range(6):
    for col in range(7):
        print(Board2[row][col], end = "",)
    print()


#Task: make a 2D array to store sales of 5 salespersons' sales for 12 months
from random import randint
Sales = [[0 for month in range(12)]for salespersons in range(5)]
#Task: ask user to enter sales for each person for each month
for salespersons in range(5):
    print("Enter sales for sales person", salespersons+1)
    for month in range(12):
      print("Enter sales for month", month+1)
      Sales[salespersons][month] = randint(0,20)
print(Sales)
# #Task: calculate the average sales for each sales person and average sales of all salesperson
# for salespersons in range(5):
#     Sum = 0
#     for month in range(12):
#         Sum = Sum + Sales[salespersons][month]
#     print("Avg of salespsersons",salespersons+1,"is: ",Sum/12)
# #Task: cal the highest and lowest sales for each sales person for each month
# h = 0
# j = 0
#
# for salespersons in range(5):
#     highest = Sales[salespersons][0]
#     lowest = Sales[salespersons][0]
#     for month in range(12):
#         if Sales[salespersons][month]>highest:
#             h = month+1
#         if Sales[salespersons][month]<lowest:
#             j = month+1
#     print("The month of highest sales of salesperson",salespersons+1 , "is", h ,"and the month of lowest sales of salespersons", salespersons+1, "is", j)
# #Task: make a 1d array bonus, that calculates bonus for each sales person based on the formula
# # total of 10% of (sales for the month * month number)
# Bonus = [0 for i in range(5)]
# for salespersons in range(5):
#     total = 0
#     for month in range(12):
#         total = total + (Sales[salespersons][month] * month)
#     Bonus[salespersons] = total * 0.1
# print("BONUS = ",Bonus)

