marks = [78, 92, 65, 88, 54] 
total= sum(marks)
print(total)
highestnum=max(marks)
print(highestnum)
lowestnum=min(marks)
print(lowestnum)
average = total / len(marks)
print(average)
count = 0
for mark in marks:
    if mark > 70:
        count += 1
print(count)