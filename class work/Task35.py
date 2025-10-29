#Task35:


def longestSub(str1, str2):
    pos1 = 0
    pos2 = 0
    subStr = ""
    max = ""
    while pos2 < len (str2):
        if str1[pos1] == str2[pos2]:
            subStr = subStr + str1[pos1]
            pos1 = pos1 + 1
            pos2 = pos2 + 1
        elif len(max) < len(subStr):
            max = subStr
            subStr = ""
            pos1 = 0
        else:
            pos2 = pos2 + 1
    return max
print (longestSub("racecar","carracer"))