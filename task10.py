students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)] 
for name, marks in students:
    print(f"{name} scored {marks}")
topper_name = ""
highest_marks = 0
for name, marks in students:
    if marks > highest_marks:
        highest_marks = marks
        topper_name = name
print("Topper:", topper_name, highest_marks)
passed = []
for name, marks in students:
    if marks >= 70:
        passed.append(name)
print("Passed:", passed)