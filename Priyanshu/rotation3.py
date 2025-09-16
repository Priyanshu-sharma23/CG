import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # for 3D plotting

def rotate_3d_z(points, theta):
    """
    Rotate 3D points around Z-axis by angle theta (radians).

    points: numpy array of shape (n_points, 3)
    theta: rotation angle in radians
    """
    rotation_matrix = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0,              0,             1]
    ])
    return points.dot(rotation_matrix.T)

# Cube corner points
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

# Rotate cube 45 degrees around Z-axis
theta = np.pi / 4  # 45 degrees in radians
rotated_points = rotate_3d_z(points, theta)

# Plotting
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Function to draw cube edges
def draw_cube(ax, pts, color, label):
    edges = [
        (0,1),(1,2),(2,3),(3,0),  # bottom face
        (4,5),(5,6),(6,7),(7,4),  # top face
        (0,4),(1,5),(2,6),(3,7)   # vertical edges
    ]
    for edge in edges:
        p1, p2 = pts[edge[0]], pts[edge[1]]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]], color=color)
    ax.scatter(pts[:,0], pts[:,1], pts[:,2], color=color, label=label)

# Draw original and rotated cubes
draw_cube(ax, points, 'blue', 'Original Cube')
draw_cube(ax, rotated_points, 'red', 'Rotated Cube')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3D Rotation around Z-axis')
ax.legend()
plt.show()
