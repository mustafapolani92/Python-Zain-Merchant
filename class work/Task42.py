maths_marks = []
cs_marks = []
physics_marks = []
avg_marks = [0,0,0,0]
for i in range (4):
    print("Student",i+1,":")
    maths_mark = int(input("Enter maths marks: "))
    cs_mark = int(input("Enter cs marks: "))
    physics_mark = int(input("Enter physics marks: "))
    maths_marks = maths_marks + [maths_mark]
    cs_marks = cs_marks + [cs_mark]
    physics_marks = physics_marks + [physics_mark]


highest_maths_mark = max(maths_marks)
lowest_maths_mark = min(maths_marks)
highest_cs_mark = max(cs_marks)
lowest_cs_mark = min(cs_marks)
highest_physics_mark = max(physics_marks)
lowest_physics_mark = min(physics_marks)


for i in range (4):
    total_mark = maths_marks[i] + cs_marks[i] + physics_marks[i]
    avg_marks[i] = total_mark / 3

total_maths_mark = 0
total_cs_mark = 0
total_physics_mark = 0

for i in range (4):
    total_maths_mark = (total_maths_mark + maths_marks[i])
    total_cs_mark = total_cs_mark + cs_marks[i]
    total_physics_mark = total_physics_mark + physics_marks[i]

avg_maths_mark = total_maths_mark / 4
avg_physics_mark = total_physics_mark / 4
avg_cs_mark = total_cs_mark / 4
total_class_marks = total_maths_mark + total_physics_mark + total_cs_mark
avg_class_marks = total_class_marks / 12

print("Maths marks are = " , maths_marks)
print("Physics marks are" , physics_marks)
print("Cs marks are" , cs_marks)
print("Highest maths marks are", highest_maths_mark , "and lowest maths marks are", lowest_maths_mark )
print("Highest physics marks are", highest_physics_mark , "and lowest physics marks are", lowest_physics_mark )
print("Highest cs marks are", highest_cs_mark , "and lowest cs marks are", lowest_cs_mark )
for i in range (4):
    print("Avg marks of Student", [i+1] , "is" , avg_marks[i])
print("Avg maths marks of class is", avg_maths_mark)
print("Avg physics marks of class is", avg_physics_mark)
print("Avg cs marks of class is", avg_cs_mark)
print("Total avg class marks is", avg_class_marks)
