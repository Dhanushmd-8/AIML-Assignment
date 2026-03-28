students = {}

# Input student data
for i in range(5):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

# Find topper
topper = max(students, key=students.get)
top_marks = students[topper]

# Calculate class average
total = sum(students.values())
average = total / len(students)

# Function to assign grade
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

# Display results
print("\n--- Student Details ---")
for name, marks in students.items():
    grade = get_grade(marks)
    print(name, "-> Marks:", marks, ", Grade:", grade)

print("\nTopper:", topper, "with", top_marks, "marks")
print("Class Average:", average)