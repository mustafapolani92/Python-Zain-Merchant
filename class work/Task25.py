#Task25:

#
# Word = input("Write your Word: ")
# i = 0
#
# while i < len(Word):
#     Count = 1
#     while i + 1 < len(Word) and Word[i] == Word[i + 1]:
#         Count = Count + 1
#         i = i + 1
#     print(Word[i], Count)
#     i = i + 1
#






STR1 = input("Enter your string: ")
x = 0
while len(STR1)> x :
    count = 1
    while x+1 < len(STR1) and STR1[x]==STR1[x + 1]:
        count = count + 1
        x = x + 1
    print(STR1[x],count)
    x = x + 1













