numString = input("Enter a number: ")
try:
    num = int(numString) # value error
    ans = 10/num #zero division error
    print(ans)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Incorrect data type")
