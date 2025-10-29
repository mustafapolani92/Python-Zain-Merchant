#Task22: Take input from the user and check if the parentheses are correct
# constraints: length of string > 1 and only one type of parentheses required

#()
#)(
#(())
#)()(


# P = input("Enter your parentheses: ")
# count = 0
#
# if len(P)>1:
#     for i in range(0,len(P)):
#         if P[i] == "(":
#             count= count + 1
#         elif P[i]== ")":
#             count = count - 1
# else:
#     print("Error Please Enter more than one bracket")
#
# if count == 0 and len(P)>1:
#       print("Parentheses correct")
# else:
#       print("Parentheses incorrect")







X = input("Enter the parentheses: ")
count = 0
if len(X)>1:
   for i in range (0,len(X)):
      if X[i] == "(":
          count = count + 1
      elif X[i] == ")":
          count = count - 1
else:
    print("Error the length of parentheses in incorrect ")
if count == 0 and len(X)> 0 :
    print("Parentheses is correct")
else:
    print("Parentheses is incorrect")







