#Task33:Take a Parameter and return true if all characters are upper otherwise return false.

def sentence(a):
    flag = "TRUE"
    if a == a.upper():
        flag = "TRUE"
    else:
        flag = "FALSE"
    return flag
print(sentence("MY NAME IS MUSTAFA"))

