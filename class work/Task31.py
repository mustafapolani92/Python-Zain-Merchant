#Task31:Make a function that takes 3 parameters and it calls another function that takes
# two parameters at a time and returns sum of both
def function1(num1,num2):
     sum = num1 + num2
     return sum
def function2(a,b,c):
     totalsum = 0
     totalsum = totalsum + function1(a,b) + function1(a,c) + function1(b,c)
     return totalsum
result = (function2(1,2,3))
print(result)

