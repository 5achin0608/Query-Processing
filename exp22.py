import matplotlib.pyplot as plt

x_data = [1, 2, 3, 4, 5]
y_data = [2, 4, 6, 8, 10]

plt.plot(x_data, y_data)
plt.title("Simple Linear Relationship Plot")
plt.xlabel("X-Axis: Increasing Input Values")
plt.ylabel("Y-Axis: Doubled Output Values")
plt.grid(True)
plt.show()
