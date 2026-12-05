student = ("BSIT-12", "Sara", 88) 
roll_no , name, marks =student
print(f"rollno:'{roll_no}'  name:'{name}'  marks:'{marks}' ")
student_list = list(student)
student_list[2] = 95
student = tuple(student_list)
print(student)