import matplotlib.pyplot as plt
import numpy as np
# Generate sample data
x = np.random.rand(50)
y = np.random.rand(50)
# Create the plot
plt.figure(figsize=(8, 5))
plt.scatter(x, y,
s=100, # Size of the circles
facecolors='none'
, # Makes the center empty
edgecolors='blue'
, # Color of the border
linewidths=1.5) # Thickness of the border
plt.title("Scatter Plot with Empty Circles")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()