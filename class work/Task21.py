#Task21: Take two inputs from the user and shuffle tham into one for eg:
#Input1 = Comp Input2 = ter
#Output = Ctoempr






Word1 = input("Enter your 1st word: ")
Word2 = input("Enter your 2nd word: ")
Word3 = " "
count= 0
if len(Word1)>=len(Word2):
    for i in range(0,len(Word1)):

        if count >= len(Word2):
            Word3 = Word3 + Word1[i]
            count = count + 1
        else:
            Word3 = Word3 + Word1[i] + Word2[i]
            count = count + 1
else:
    for i in range(0,len(Word2)):

        if count >= len(Word1):
            Word3 = Word3 + Word2[i]
            count = count + 1
        else:
            Word3 = Word3 + Word1[i] + Word2[i]
            count = count + 1
print(Word3)