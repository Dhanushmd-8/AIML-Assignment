import matplotlib.pyplot as plt

# Sample dataset (Student Marks)
subjects = ["Math", "Science", "English", "History", "Computer"]
marks = [85, 90, 78, 70, 95]

# ----------- Bar Chart -----------
plt.figure()
plt.bar(subjects, marks)
plt.title("Marks in Different Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# ----------- Pie Chart -----------
plt.figure()
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Marks Distribution")
plt.show()

# ----------- Histogram -----------
plt.figure()
plt.hist(marks)
plt.title("Marks Distribution Frequency")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()