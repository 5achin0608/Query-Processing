import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)

n = 50
x = np.random.rand(n)
y = np.random.rand(n)
sizes = (np.random.rand(n) * 50) ** 2
colors = np.random.rand(n)

plt.figure(figsize=(10, 6))
scatter = plt.scatter(
    x, y,
    s=sizes,
    c=colors,
    alpha=0.6,
    edgecolors='blue',
    facecolors='none',
    linewidths=2
)

plt.title("Scatter Plot of Randomly Distributed 'Balls' of Different Sizes", fontsize=14)
plt.xlabel("Random X Coordinate", fontsize=12)
plt.ylabel("Random Y Coordinate", fontsize=12)
plt.colorbar(scatter, label='Color Intensity Scale')
plt.grid(True, linestyle='--', alpha=0.5)

plt.savefig('random_scatter_plot.png')
plt.show()
