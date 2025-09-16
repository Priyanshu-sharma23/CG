import numpy as np
import matplotlib.pyplot as plt

def shear_3d(points, shxy=0, shxz=0, shyx=0, shyz=0, shzx=0, shzy=0):
    """
    Shear 3D points with given shear factors.

    Parameters:
    - shxy: shear of x relative to y
    - shxz: shear of x relative to z
    - shyx: shear of y relative to x
    - shyz: shear of y relative to z
    - shzx: shear of z relative to x
    - shzy: shear of z relative to y
    """
    shear_matrix = np.array([
        [1,   shxy, shxz],
        [shyx, 1,   shyz],
        [shzx, shzy, 1  ]
    ])
    return points.dot(shear_matrix.T)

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

# Apply 3D shearing: example shear factors
sheared_points = shear_3d(points, shxy=1.0, shyz=0.5, shzx=0.2)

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

# Draw original and sheared cubes
draw_cube(ax, points, 'blue', 'Original Cube')
draw_cube(ax, sheared_points, 'red', 'Sheared Cube')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3D Shearing')
ax.legend()
plt.show()
