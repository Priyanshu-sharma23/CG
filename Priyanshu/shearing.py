import numpy as np
import matplotlib.pyplot as plt

def shear_x(points, shx):
    """
    Shear points horizontally by shx.
    """
    shear_matrix = np.array([[1, shx],
                             [0, 1]])
    return points.dot(shear_matrix.T)

def shear_y(points, shy):
    """
    Shear points vertically by shy.
    """
    shear_matrix = np.array([[1, 0],
                             [shy, 1]])
    return points.dot(shear_matrix.T)

# Original points (a rectangle)
points = np.array([[1, 1], [3, 1], [3, 2], [1, 2], [1, 1]])  # closed rectangle

# Apply shearing
sheared_x = shear_x(points, shx=1)  # shear horizontally by 1
sheared_y = shear_y(points, shy=0.5)  # shear vertically by 0.5

# Plotting
plt.figure(figsize=(8, 6))
plt.axis('equal')

plt.plot(points[:, 0], points[:, 1], 'bo-', label='Original')
plt.plot(sheared_x[:, 0], sheared_x[:, 1], 'ro-', label='Sheared Horizontally (shx=1)')
plt.plot(sheared_y[:, 0], sheared_y[:, 1], 'go-', label='Sheared Vertically (shy=0.5)')

plt.legend()
plt.title('2D Shearing')
plt.grid(True)
plt.show()
