# Sort a list using sort() and lambda key
numbers = [5, 2, 9, 1]
numbers.sort()
print(numbers)

#lambda key
students = [("Asha", 80), ("Ravi", 65), ("Meera", 92)]
students.sort(key=lambda s: s[1])
print(students)
