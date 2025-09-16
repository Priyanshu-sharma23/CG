import numpy as np
import matplotlib.pyplot as plt

def scale(points, sx, sy):
    """
    Scale points by sx and sy along x and y axes.
    """
    scaling_matrix = np.array([[sx, 0],
                               [0, sy]])
    return points.dot(scaling_matrix.T)

# Original points (a rectangle)
points = np.array([[1, 1], [3, 1], [3, 2], [1, 2], [1, 1]])  # closed rectangle

# Perform scaling
scaled_up = scale(points, sx=2, sy=1.5)     # scale up x by 2 and y by 1.5
scaled_down = scale(points, sx=0.5, sy=0.5) # scale down by half

# Plotting
plt.figure(figsize=(8, 6))
plt.axis('equal')

plt.plot(points[:, 0], points[:, 1], 'bo-', label='Original')
plt.plot(scaled_up[:, 0], scaled_up[:, 1], 'ro-', label='Scaled Up (2x, 1.5x)')
plt.plot(scaled_down[:, 0], scaled_down[:, 1], 'go-', label='Scaled Down (0.5x, 0.5x)')

plt.legend()
plt.title('2D Scaling')
plt.grid(True)
plt.show()
