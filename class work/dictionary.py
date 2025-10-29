#dictionary
#{ index : itemValue,...}
d = {1:"Computer",2:"Science",3:"with"}
print(d.pop(1))#pop index
print(d.popitem())# popitem() = return last item with the index
print(d)
for data in d:
    print(d[data])
d["Teacher"] = "Mustafa"
print(d)
print(d["Teacher"])

# TASK: make a dictionary with 10 words as index and their meanings as item value
# take input of a string from the user and replace all  the words in the string
# with their meaning from the dictionary
