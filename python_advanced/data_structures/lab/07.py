# just for the tuple
# input
students_count = int(input())

# logic
students = {}

for _ in range(students_count):
    command = input()
    student, grade = tuple(command.split())
    grade = float(grade)
    if student not in students:
        students[student] = ()
    students[student] += (grade,)

# output
for student, grades in students.items():
    #grades = tuple(grades) # this is a fix for a weak warning on the next line, not really needed
    print(f"{student} -> {' '.join([f'{grade:.2f}' for grade in grades])} (avg: {sum(grades)/len(grades):.2f})")