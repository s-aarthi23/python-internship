marks = [80, 90, 75, 85, 70]
highest_mark = marks[0]
for mark in marks:
    if mark > highest_mark:
        highest_mark = mark
print("Highest mark:", highest_mark)