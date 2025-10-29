#Task32:make a function that takes a string parameter and return a string with reversed vowels


def reversedVowel(inString):
    left = ""
    right = ""
    leftPos = 0
    rightPos = len(inString) - 1
    while leftPos < rightPos:
        if inString[leftPos] not in ("a", "e", "i", "o", "u"):
            left = left + inString[leftPos]
            leftPos = leftPos + 1
        if inString[rightPos] not in  ("a", "e", "i", "o", "u"):
            right = inString[rightPos] + right
            rightPos = rightPos - 1
        if inString[rightPos] in ("a", "e", "i", "o", "u") and inString[leftPos] in ("a", "e", "i", "o", "u"):
            left = left + inString[rightPos]
            right = inString[leftPos] + right
            rightPos = rightPos - 1
            leftPos = leftPos + 1
    if len(inString)% 2 == 0:
      return left + right
    else:
        return left + inString[leftPos] + right

print(reversedVowel("icecream"))























