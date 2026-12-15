numbers = [10, 15, 20, 25, 30, 35]
even_count = 0
odd_count = 0
for number in numbers:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Count of even numbers:", even_count)
print("Count of odd numbers:", odd_count)