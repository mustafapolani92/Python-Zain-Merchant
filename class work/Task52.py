#Task52: Use the file created in 51 and display all the names from the file

NameStore = open("../NameFile.txt", "r")
text = NameStore.readline()
while len(text)>0:
    print(text.strip())#Strip() \n ko sahi krne mai kaam aata
    text = NameStore.readline()
NameStore.close()

