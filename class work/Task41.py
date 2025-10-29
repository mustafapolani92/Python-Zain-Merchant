maths_marks = []
cs_marks = []
physics_marks = []
for i in range (10):
    print("Student",i+1,": ")
    maths_mark = input("Enter maths marks: ")
    cs_mark = input("Enter cs marks: ")
    physics_mark = input("Enter physics marks: ")
    maths_marks = maths_marks + [maths_mark]
    cs_marks = cs_marks + [cs_mark]
    physics_marks = physics_marks + [physics_mark]
print("Math marks:", maths_marks)
print("CS marks:", cs_marks)
print("Physics marks:", physics_marks)


