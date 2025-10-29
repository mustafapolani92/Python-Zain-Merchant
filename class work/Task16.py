#TASK16: Take an input from the user and output fibonacci
#sequence of that many terms
#1 1 2 3 5 8 13 21 34 55

#
# print("Task Number 16: ")
# i = 0
# term = int(input("How many times you want to run the Fibonacci sequence: "))
#
# if term == 0:
#     print("Sorry error, please try again later!!")
# else:
#     prev = 1
#     num = 1  # Start the Fibonacci sequence from 1
#     second_last = 0
#
#     print(prev, end=" ")  # Print the first number (1)
#
#     i = i + 1
#
#     while i < term:
#         second_last = prev
#         prev = num
#         new = prev + second_last
#         num = new
#         print(new, end=" ")  # Print the next Fibonacci number
#         i = i + 1

terms = int(input("How many times do you want to run this sequence: "))
x = 2
h = 0
prev = 1
num = 1
second_last = 0
if  terms == 0:
    print("Error the digit or the term enter is wrong ")
else:
    print(prev, end=" ")
    print(prev, end=" ")

    while terms > x:
        second_last = prev
        prev = num
        h = second_last + prev
        num = h
        print(h, end = " ")
        x = x + 1



# 1 1 2 3 5 8