import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # needed for 3D plotting

def translate_3d(points, tx, ty, tz):
    """
    Translate 3D points by (tx, ty, tz).

    points: numpy array of shape (n_points, 3)
    tx, ty, tz: translation distances
    """
    translation_vector = np.array([tx, ty, tz])
    return points + translation_vector

# Original 3D points (a cube corners)
points = np.array([
    [0, 0, 0],
    [1, 0, 0],
    [1, 1, 0],
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 1]
])

# Translate by (2, 3, 4)
translated_points = translate_3d(points, tx=2, ty=3, tz=4)

# Plotting
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot original points
ax.scatter(points[:, 0], points[:, 1], points[:, 2], color='blue', label='Original Points')

# Plot translated points
ax.scatter(translated_points[:, 0], translated_points[:, 1], translated_points[:, 2], color='red', label='Translated Points')

# Optionally connect points to form cube edges
def draw_cube(ax, pts, color):
    edges = [
        (0,1),(1,2),(2,3),(3,0),  # bottom face
        (4,5),(5,6),(6,7),(7,4),  # top face
        (0,4),(1,5),(2,6),(3,7)   # vertical edges
    ]
    for edge in edges:
        p1, p2 = pts[edge[0]], pts[edge[1]]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]], color=color)

draw_cube(ax, points, 'blue')
draw_cube(ax, translated_points, 'red')

ax.legend()
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3D Translation')

plt.show()
