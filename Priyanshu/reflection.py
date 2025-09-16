import numpy as np
import matplotlib.pyplot as plt

def reflect_x(points):
    """
    Reflect points about the x-axis.
    """
    reflection_matrix = np.array([[1, 0],
                                  [0, -1]])
    return points.dot(reflection_matrix.T)

def reflect_y(points):
    """
    Reflect points about the y-axis.
    """
    reflection_matrix = np.array([[-1, 0],
                                  [0, 1]])
    return points.dot(reflection_matrix.T)

# Original points (a diamond shape)
points = np.array([[1, 0], [0, 1], [-1, 0], [0, -1], [1, 0]])  # Closed shape

# Perform reflections
reflected_x = reflect_x(points)
reflected_y = reflect_y(points)

# Plotting
plt.figure(figsize=(8, 8))
plt.axis('equal')

plt.plot(points[:, 0], points[:, 1], 'bo-', label='Original')
plt.plot(reflected_x[:, 0], reflected_x[:, 1], 'ro-', label='Reflected about X-axis')
plt.plot(reflected_y[:, 0], reflected_y[:, 1], 'go-', label='Reflected about Y-axis')

plt.legend()
plt.title('2D Reflection')
plt.grid(True)
plt.show()
