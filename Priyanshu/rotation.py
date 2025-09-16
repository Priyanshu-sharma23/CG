import numpy as np
import matplotlib.pyplot as plt

def translate(points, tx, ty):
    translation_vector = np.array([tx, ty])
    return points + translation_vector

def rotate(points, theta):
    rotation_matrix = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta),  np.cos(theta)]
    ])
    return points.dot(rotation_matrix.T)
     
# Original points (a square around origin)
points = np.array([[1, 0], [0, 1], [-1, 0], [0, -1], [1, 0]])  # Close the shape by repeating first point

# Perform transformations
translated_points = translate(points, tx=2, ty=3)
rotated_points = rotate(points, theta=np.pi/4)
translated_then_rotated = rotate(translated_points, theta=np.pi/4)

# Plotting
plt.figure(figsize=(8, 8))
plt.axis('equal')

# Original points
plt.plot(points[:, 0], points[:, 1], 'bo-', label='Original')

# Translated points
plt.plot(translated_points[:, 0], translated_points[:, 1], 'ro-', label='Translated')

# Rotated points
plt.plot(rotated_points[:, 0], rotated_points[:, 1], 'go-', label='Rotated')

# Translated then rotated points
plt.plot(translated_then_rotated[:, 0], translated_then_rotated[:, 1], 'mo-', label='Translated + Rotated')

plt.legend()
plt.title('2D Transformation: Translation and Rotation')
plt.grid(True)
plt.show()
