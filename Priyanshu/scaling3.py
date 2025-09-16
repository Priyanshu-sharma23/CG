import numpy as np
import matplotlib.pyplot as plt

def scale_3d(points, sx, sy, sz):
    """
    Scale 3D points by sx, sy, sz along each axis.

    points: numpy array of shape (n_points, 3)
    sx, sy, sz: scaling factors
    """
    scaling_matrix = np.array([
        [sx, 0, 0],
        [0, sy, 0],
        [0, 0, sz]
    ])
    return points.dot(scaling_matrix.T)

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

# Scale factors (e.g., double x, half y, triple z)
scaled_points = scale_3d(points, sx=2, sy=0.5, sz=3)

# Plotting
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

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

# Draw original and scaled cubes
draw_cube(ax, points, 'blue', 'Original Cube')
draw_cube(ax, scaled_points, 'red', 'Scaled Cube')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3D Scaling')
ax.legend()
plt.show()
