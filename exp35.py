import matplotlib.pyplot as plt

math_marks = [88, 92, 80, 89, 100, 80, 60, 100, 80, 34]
science_marks = [35, 79, 79, 48, 100, 88, 32, 45, 20, 30]
marks_range = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

students = range(1, 11)

plt.figure(figsize=(10, 6))

plt.scatter(students, math_marks, marker='o', label='Math Marks', color='blue')
plt.scatter(students, science_marks, marker='x', label='Science Marks', color='red')

plt.title('Comparison of Math and Science Marks')
plt.xlabel('Student Number')
plt.ylabel('Marks Scored')

plt.xticks(students)
plt.yticks(marks_range)

plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.show()
