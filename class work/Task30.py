#Task30:returns the length of last word

def sentence(a):
    i= len(a) - 1
    count = 0
    while i >= 0 and a[i] == ' ':
           i -= 1
    if i < 0:
          print("Error: Empty string or only spaces")
          return
    while i >=0 and a[i] !=  ' ':
           i = i - 1
           count = count + 1

    return(count)


print(sentence("WELCOME TO MY YOUTUBE CHANNEL"))
