marks = [80, 90, 75, 85, 70]
total = 0
even_count = 0
odd_count = 0
highest_mark = marks[0]
for mark in marks:  
    total += mark
    if mark > highest_mark:
        highest_mark = mark
    if mark % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
average = total / len(marks)
print("Total marks:", total)
print("Average marks:", average)
print("Highest mark:", highest_mark)
print("Count of even numbers:", even_count)
print("Count of odd numbers:", odd_count)