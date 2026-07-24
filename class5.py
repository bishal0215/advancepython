import numpy as np

# Number of students
n = int(input("Enter the number of students: "))

names = []
marks = []

# Input student details
for i in range(n):
    print(f"\nEnter details for Student {i+1}")
    name = input("Name: ")
    names.append(name)

    student_marks = []
    for j in range(4):
        mark = float(input(f"Enter marks for Subject {j+1}: "))
        student_marks.append(mark)

    marks.append(student_marks)

# Convert list to NumPy array
marks = np.array(marks)

# Print Grade Sheet
print("\n" + "=" * 90)
print("                             STUDENT GRADE SHEET")
print("=" * 90)
print(f"{'Name':<15}{'Sub1':>8}{'Sub2':>8}{'Sub3':>8}{'Sub4':>8}{'Total':>10}{'Avg':>10}{'Grade':>10}")
print("-" * 90)

for i in range(n):
    total = np.sum(marks[i])
    average = np.mean(marks[i])

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    print(f"{names[i]:<15}"
          f"{marks[i][0]:>8.1f}"
          f"{marks[i][1]:>8.1f}"
          f"{marks[i][2]:>8.1f}"
          f"{marks[i][3]:>8.1f}"
          f"{total:>10.1f}"
          f"{average:>10.2f}"
          f"{grade:>10}")

print("=" * 90)

# Overall Statistics
print("\nCLASS SUMMARY")
print("-------------")
print("Highest Mark in Class :", np.max(marks))
print("Lowest Mark in Class  :", np.min(marks))
print("Class Average         :", np.mean(marks))