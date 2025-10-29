
# Initialize variables
names = []
total = 0

# Collect names until "0" is entered
name = input("Enter student name: ")
if name != "0":
    names = [name]  # Start the list with the first name
    total = 1
    while name != "0":
        name = input("Enter student name: ")
        if name != "0":
            names += [name]  # Concatenate the new name to the list
            total += 1

# Find the shortest name
if total > 0:
    shortest_name = names[0]
    for n in names:
        if len(n) < len(shortest_name):
            shortest_name = n
    print("Shortest name:", shortest_name)
else:
    print("No names entered.")

shortestname = ["Student_" + str(i+1) for i in range(total)]

