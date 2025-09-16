import numpy as np
import matplotlib.pyplot as plt

def reflect_xy(points):
    """Reflect points about the XY-plane (z -> -z)"""
    reflection_matrix = np.array([
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, -1]
    ])
    return points.dot(reflection_matrix.T)

def reflect_yz(points):
    """Reflect points about the YZ-plane (x -> -x)"""
    reflection_matrix = np.array([
        [-1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ])
    return points.dot(reflection_matrix.T)

def reflect_xz(points):
    """Reflect points about the XZ-plane (y -> -y)"""
    reflection_matrix = np.array([
        [1, 0, 0],
        [0, -1, 0],
        [0, 0, 1]
    ])
    return points.dot(reflection_matrix.T)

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

# Reflect the cube about different planes
reflected_xy = reflect_xy(points)
reflected_yz = reflect_yz(points)
reflected_xz = reflect_xz(points)

# Plotting
fig = plt.figure(figsize=(12, 10))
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

# Draw all cubes
draw_cube(ax, points, 'blue', 'Original Cube')
draw_cube(ax, reflected_xy, 'red', 'Reflected about XY-plane')
draw_cube(ax, reflected_yz, 'green', 'Reflected about YZ-plane')
draw_cube(ax, reflected_xz, 'magenta', 'Reflected about XZ-plane')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3D Reflection about Coordinate Planes')
ax.legend()
plt.show()
