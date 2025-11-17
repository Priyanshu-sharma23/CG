# file: exp1_dda_line_circle.py
# Window title: "DDA Algorithm"
# Run: python exp1_dda_line_circle.py

import pygame, sys, time, math

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("DDA Algorithm")
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
screen.fill(WHITE)
pygame.display.flip()

def draw_line_dda(x1, y1, x2, y2, color=RED, delay=0.001):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy))) or 1
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        pygame.draw.circle(screen, color, (round(x), round(y)), 1)
        x += x_inc
        y += y_inc
    pygame.display.update()

def dda_circle(xc, yc, r, color=BLACK, delay=0.002):
    # parametric DDA-like approach from your code
    d_theta = 1 / max(1, r)
    theta = 0.0
    while theta <= 2 * math.pi:
        x = xc + round(r * math.cos(theta))
        y = yc + round(r * math.sin(theta))
        screen.set_at((int(x), int(y)), color)
        theta += d_theta
    pygame.display.update()

# Draw sample shapes
draw_line_dda(100, 100, 700, 500)
draw_line_dda(100, 500, 700, 100)
dda_circle(400, 300, 120)

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
sys.exit()




# file: exp2_bresenham_line_circle_ellipse.py
# Window title: "Bresenham Algorithm"
# Run: python exp2_bresenham_line_circle_ellipse.py

import pygame, sys, time, math

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Bresenham Algorithm")
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0,0,0)
screen.fill(WHITE)
pygame.display.flip()

def draw_line_bresenham(x1, y1, x2, y2, color=RED):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1
    err = dx - dy
    x, y = x1, y1
    while True:
        pygame.draw.circle(screen, color, (x, y), 1)
        if x == x2 and y == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x += sx
        if e2 < dx:
            err += dx
            y += sy

def plot_circle_points(surface, xc, yc, x, y, color):
    pts = [
        (xc + x, yc + y), (xc - x, yc + y),
        (xc + x, yc - y), (xc - x, yc - y),
        (xc + y, yc + x), (xc - y, yc + x),
        (xc + y, yc - x), (xc - y, yc - x)
    ]
    for p in pts:
        surface.set_at((int(p[0]), int(p[1])), color)
    # don't flip inside helper; caller will update

def bresenham_circle(surface, xc, yc, r, color=BLACK):
    x = 0
    y = r
    d = 3 - 2 * r
    plot_circle_points(surface, xc, yc, x, y, color)
    while x <= y:
        if d < 0:
            d = d + 4 * x + 6
        else:
            d = d + 4 * (x - y) + 10
            y -= 1
        x += 1
        plot_circle_points(surface, xc, yc, x, y, color)

def bresenham_ellipse(surface, xc, yc, a, b, color=BLACK):
    # corrected midpoint ellipse implementation (keeps your style)
    x = 0
    y = b
    a2 = a * a
    b2 = b * b
    d1 = b2 - (a2 * b) + (0.25 * a2)
    dx = 2 * b2 * x
    dy = 2 * a2 * y
    while dx < dy:
        # 4-way symmetry
        for px, py in [(xc+x,yc+y),(xc-x,yc+y),(xc+x,yc-y),(xc-x,yc-y)]:
            surface.set_at((int(px),int(py)), color)
        if d1 < 0:
            x += 1
            dx += 2 * b2
            d1 += dx + b2
        else:
            x += 1
            y -= 1
            dx += 2 * b2
            dy -= 2 * a2
            d1 += dx - dy + b2
    d2 = b2*(x+0.5)**2 + a2*(y-1)**2 - a2*b2
    while y >= 0:
        for px, py in [(xc+x,yc+y),(xc-x,yc+y),(xc+x,yc-y),(xc-x,yc-y)]:
            surface.set_at((int(px),int(py)), color)
        if d2 > 0:
            y -= 1
            dy -= 2 * a2
            d2 += a2 - dy
        else:
            y -= 1
            x += 1
            dx += 2 * b2
            dy -= 2 * a2
            d2 += dx - dy + a2

# Draw demo shapes
draw_line_bresenham(200, 500, 300, 100, RED)
bresenham_circle(screen, 300, 300, 100, BLACK)
bresenham_ellipse(screen, 500, 300, 150, 80, BLACK)

pygame.display.update()

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
sys.exit()





# file: exp3_midpoint_circle.py
# Window title: "Midpoint Circle"
# Run: python exp3_midpoint_circle.py

import pygame, math, sys

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Midpoint Circle")
WHITE = (255, 255, 255)
BLACK = (0,0,0)
screen.fill(WHITE)
pygame.display.flip()

def midpoint_circle(radius, xc=0, yc=0):
    x = 0
    y = radius
    d = 1 - radius
    points = []
    def plot_circle_points(cx, cy, x, y):
        points.extend([
            (cx + x, cy + y),
            (cx - x, cy + y),
            (cx + x, cy - y),
            (cx - x, cy - y),
            (cx + y, cy + x),
            (cx - y, cy + x),
            (cx + y, cy - x),
            (cx - y, cy - x),
        ])
    plot_circle_points(xc, yc, x, y)
    while x < y:
        if d < 0:
            d += 2 * x + 1
        else:
            d += 2 * (x - y) + 1
            y -= 1
        x += 1
        plot_circle_points(xc, yc, x, y)
    return points

radius = 100
center_x, center_y = 250, 250
circle_points = midpoint_circle(radius, center_x, center_y)
for point in circle_points:
    screen.set_at((int(point[0]), int(point[1])), BLACK)
pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
sys.exit()




# file: exp4_midpoint_ellipse.py
# Window title: "Midpoint Ellipse"
# Run: python exp4_midpoint_ellipse.py

import pygame, sys
pygame.init()
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Midpoint Ellipse")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
screen.fill(WHITE)
pygame.display.flip()

def plot_ellipse_points(surface, cx, cy, x, y, color):
    pts = [(cx + x, cy + y), (cx - x, cy + y), (cx + x, cy - y), (cx - x, cy - y)]
    for p in pts:
        surface.set_at((int(p[0]), int(p[1])), color)

def midpoint_ellipse(surface, cx, cy, a, b, color):
    a2 = a * a
    b2 = b * b
    x = 0
    y = b
    d1 = b2 - (a2 * b) + (0.25 * a2)
    dx = 2 * b2 * x
    dy = 2 * a2 * y
    while dx < dy:
        plot_ellipse_points(surface, cx, cy, x, y, color)
        if d1 < 0:
            x += 1
            dx += 2 * b2
            d1 += dx + b2
        else:
            x += 1
            y -= 1
            dx += 2 * b2
            dy -= 2 * a2
            d1 += dx - dy + b2
    d2 = (b2) * ((x + 0.5) ** 2) + (a2) * ((y - 1) ** 2) - (a2 * b2)
    while y >= 0:
        plot_ellipse_points(surface, cx, cy, x, y, color)
        if d2 > 0:
            y -= 1
            dy -= 2 * a2
            d2 += a2 - dy
        else:
            y -= 1
            x += 1
            dx += 2 * b2
            dy -= 2 * a2
            d2 += dx - dy + a2

def main():
    clock = pygame.time.Clock()
    a = 150
    b = 100
    cx, cy = width // 2, height // 2
    running = True
    while running:
        screen.fill(WHITE)
        midpoint_ellipse(screen, cx, cy, a, b, RED)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        clock.tick(60)
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()




# file: exp5_2d_transformations.py
# Window title: "2D Transformations"
# Run: python exp5_2d_transformations.py

import numpy as np
import matplotlib.pyplot as plt

def apply_transformation(points_homogeneous, transformation_matrix):
    return np.dot(transformation_matrix, points_homogeneous)

def plot_triangle(ax, points_homogeneous, color='b', label=None):
    xs = np.append(points_homogeneous[0, :], points_homogeneous[0, 0])
    ys = np.append(points_homogeneous[1, :], points_homogeneous[1, 0])
    ax.fill(xs, ys, color=color, alpha=0.5, label=label)
    ax.plot(xs, ys, color=color)

def get_translation_matrix(tx, ty):
    return np.array([[1,0,tx],[0,1,ty],[0,0,1]])

def get_scaling_matrix(sx, sy):
    return np.array([[sx,0,0],[0,sy,0],[0,0,1]])

def get_rotation_matrix(degrees):
    theta = np.radians(degrees)
    return np.array([[np.cos(theta), -np.sin(theta), 0],[np.sin(theta), np.cos(theta), 0],[0,0,1]])

def get_shearing_matrix(shx=0, shy=0):
    return np.array([[1,shx,0],[shy,1,0],[0,0,1]])

def get_reflection_matrix(axis='x'):
    if axis == 'x': return np.array([[1,0,0],[0,-1,0],[0,0,1]])
    if axis == 'y': return np.array([[-1,0,0],[0,1,0],[0,0,1]])
    if axis == 'origin': return np.array([[-1,0,0],[0,-1,0],[0,0,1]])
    if axis == 'y=x': return np.array([[0,1,0],[1,0,0],[0,0,1]])
    if axis == 'y=-x': return np.array([[0,-1,0],[-1,0,0],[0,0,1]])
    raise ValueError("Invalid axis")

def main():
    original_shape = np.array([[1,3,2],[1,1,2],[1,1,1]])
    fig, axs = plt.subplots(2, 3, figsize=(15, 10))
    axs = axs.ravel()
    transformations = [
        ('Translated (2,2)', get_translation_matrix(2, 2), 'red'),
        ('Scaled (2x, 2y)', get_scaling_matrix(2, 2), 'green'),
        ('Rotated 45°', get_rotation_matrix(45), 'magenta'),
        ('Sheared X=1.2', get_shearing_matrix(shx=1.2), 'cyan'),
        ('Reflected X-axis', get_reflection_matrix('x'), 'orange')
    ]
    # Window title for matplotlib
    try: fig.canvas.manager.set_window_title("2D Transformations")
    except Exception: pass
    plot_triangle(axs[0], original_shape, 'blue', label='Original')
    axs[0].set_title("Original Triangle"); axs[0].axis('equal'); axs[0].legend()
    for i, (title, matrix, color) in enumerate(transformations):
        ax = axs[i + 1]
        plot_triangle(ax, original_shape, 'blue', label='Original')
        transformed = apply_transformation(original_shape, matrix)
        plot_triangle(ax, transformed, color, label=title)
        ax.set_title(title); ax.axis('equal'); ax.legend()
    plt.tight_layout(); plt.show()

if __name__ == "__main__":
    main()




# file: exp6_cohen_sutherland_clipping.py
# Window title: "Cohen-Sutherland Clipping"
# Run: python exp6_cohen_sutherland_clipping.py

import matplotlib.pyplot as plt

INSIDE = 0; LEFT = 1; RIGHT = 2; BOTTOM = 4; TOP = 8
x_min, y_min = 50, 50
x_max, y_max = 100, 100

def compute_code(x, y):
    code = INSIDE
    if x < x_min: code |= LEFT
    elif x > x_max: code |= RIGHT
    if y < y_min: code |= BOTTOM
    elif y > y_max: code |= TOP
    return code

def cohen_sutherland_clip(x1, y1, x2, y2):
    code1 = compute_code(x1, y1)
    code2 = compute_code(x2, y2)
    accept = False
    while True:
        if code1 == 0 and code2 == 0:
            accept = True; break
        elif (code1 & code2) != 0:
            break
        else:
            code_out = code1 if code1 != 0 else code2
            if code_out & TOP:
                x = x1 + (x2 - x1) * (y_max - y1) / (y2 - y1); y = y_max
            elif code_out & BOTTOM:
                x = x1 + (x2 - x1) * (y_min - y1) / (y2 - y1); y = y_min
            elif code_out & RIGHT:
                y = y1 + (y2 - y1) * (x_max - x1) / (x2 - x1); x = x_max
            elif code_out & LEFT:
                y = y1 + (y2 - y1) * (x_min - x1) / (x2 - x1); x = x_min
            if code_out == code1:
                x1, y1 = x, y; code1 = compute_code(x1, y1)
            else:
                x2, y2 = x, y; code2 = compute_code(x2, y2)
    if accept: return (x1, y1, x2, y2)
    return None

if __name__ == "__main__":
    x1, y1, x2, y2 = 30, 30, 120, 120
    fig, ax = plt.subplots()
    try: fig.canvas.manager.set_window_title("Cohen-Sutherland Clipping")
    except Exception: pass
    ax.set_xlim(0, 150); ax.set_ylim(0, 150); ax.set_aspect('equal')
    rect_x = [x_min, x_max, x_max, x_min, x_min]; rect_y = [y_min, y_min, y_max, y_max, y_min]
    ax.plot(rect_x, rect_y, color='black', linewidth=2, label='Clipping Window')
    ax.plot([x1, x2], [y1, y2], linestyle='--', color='red', label='Original Line')
    clipped = cohen_sutherland_clip(x1, y1, x2, y2)
    if clipped:
        x1c, y1c, x2c, y2c = clipped
        ax.plot([x1c, x2c], [y1c, y2c], color='green', linewidth=2.5, label='Clipped Line')
    ax.legend(loc='upper left'); plt.title("Cohen–Sutherland Line Clipping (Single Example)")
    plt.xlabel("X-axis"); plt.ylabel("Y-axis"); plt.grid(True); plt.show()




# file: exp7_liang_barsky.py
# Window title: "Liang-Barsky Clipping"
# Run: python exp7_liang_barsky.py

import matplotlib.pyplot as plt

def liang_barsky(x_min, y_min, x_max, y_max, x1, y1, x2, y2):
    dx = x2 - x1; dy = y2 - y1
    p = [-dx, dx, -dy, dy]
    q = [x1 - x_min, x_max - x1, y1 - y_min, y_max - y1]
    t_enter = 0.0; t_exit = 1.0
    for i in range(4):
        if p[i] == 0:
            if q[i] < 0: return None
        else:
            t = q[i] / p[i]
            if p[i] < 0:
                if t > t_enter: t_enter = t
            else:
                if t < t_exit: t_exit = t
    if t_enter > t_exit: return None
    x1_clip = x1 + t_enter * dx; y1_clip = y1 + t_enter * dy
    x2_clip = x1 + t_exit * dx;  y2_clip = y1 + t_exit * dy
    return x1_clip, y1_clip, x2_clip, y2_clip

x_min, y_min = 20, 20
x_max, y_max = 80, 80
x1, y1 = 10, 30
x2, y2 = 90, 60
clipped_line = liang_barsky(x_min, y_min, x_max, y_max, x1, y1, x2, y2)
print(clipped_line)
plt.figure(figsize=(8,6))
plt.plot([x_min,x_max,x_max,x_min,x_min],[y_min,y_min,y_max,y_max,y_min],'b',label='Clipping Window')
if clipped_line is not None:
    x1c,y1c,x2c,y2c = clipped_line
    plt.plot([x1,x2],[y1,y2],'r',label='Original Line')
    plt.plot([x1c,x2c],[y1c,y2c],'g',label='Clipped Line')
    plt.title('Liang-Barsky Line Clipping Algorithm'); plt.legend()
else:
    plt.title('Line is outside the clipping window')
plt.xlabel('X-axis'); plt.ylabel('Y-axis'); plt.grid(); plt.axis('equal'); plt.show()




# file: exp8_3d_transformations.py
# Window title: "3D Transformations"
# Run: python exp8_3d_transformations.py

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def apply_transformation(points, matrix):
    return matrix @ points

def plot_cube(ax, points, color='cyan', alpha=0.5, label=None):
    pts = points[:3, :].T
    faces = [[0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[1,2,6,5],[0,3,7,4]]
    face_vertices = [[pts[idx] for idx in face] for face in faces]
    poly3d = Poly3DCollection(face_vertices, alpha=alpha, facecolor=color, edgecolor='k')
    ax.add_collection3d(poly3d)
    ax.scatter(pts[:,0], pts[:,1], pts[:,2], color='k')
    if label:
        center = pts.mean(axis=0)
        ax.text(center[0], center[1], center[2], label, color='black', fontsize=12)

def get_translation_matrix(tx, ty, tz): return np.array([[1,0,0,tx],[0,1,0,ty],[0,0,1,tz],[0,0,0,1]])
def get_scaling_matrix(sx, sy, sz): return np.array([[sx,0,0,0],[0,sy,0,0],[0,0,sz,0],[0,0,0,1]])
def get_rotation_matrix_z(angle_deg):
    angle = np.radians(angle_deg); c,s = np.cos(angle), np.sin(angle)
    return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1]])
def get_shearing_matrix(shxy=0, shxz=0, shyx=0, shyz=0, shzx=0, shzy=0):
    return np.array([[1,shxy,shxz,0],[shyx,1,shyz,0],[shzx,shzy,1,0],[0,0,0,1]])
def get_reflection_matrix(axis='xy'):
    if axis=='xy': return np.array([[1,0,0,0],[0,1,0,0],[0,0,-1,0],[0,0,0,1]])
    if axis=='yz': return np.array([[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
    if axis=='xz': return np.array([[1,0,0,0],[0,-1,0,0],[0,0,1,0],[0,0,0,1]])
    if axis=='origin': return np.array([[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[0,0,0,1]])
    raise ValueError("Invalid reflection axis")

def main():
    cube = np.array([[0,1,1,0,0,1,1,0],[0,0,1,1,0,0,1,1],[0,0,0,0,1,1,1,1],[1,1,1,1,1,1,1,1]])
    fig = plt.figure(figsize=(21,14))
    try: fig.canvas.manager.set_window_title("3D Transformations")
    except Exception: pass
    axs = []
    for i in range(6):
        ax = fig.add_subplot(2,3,i+1, projection='3d'); axs.append(ax)
        ax.set_box_aspect([1,1,1]); ax.set_xlim(-2,4); ax.set_ylim(-2,4); ax.set_zlim(-2,4)
    transformations = [
        ('Translated (2,2,1)', get_translation_matrix(2,2,1), 'red'),
        ('Scaled (2x,2y,2z)', get_scaling_matrix(2,2,2), 'green'),
        ('Rotated about z', get_rotation_matrix_z(45), 'magenta'),
        ('Sheared X=1.2', get_shearing_matrix(shxy=1.2), 'cyan'),
        ('Reflected X-axis', get_reflection_matrix('xy'), 'orange')
    ]
    plot_cube(axs[0], cube, 'blue', label='Original'); axs[0].set_title("Original Cube"); axs[0].axis('equal')
    for i,(title,matrix,color) in enumerate(transformations):
        ax = axs[i+1]; plot_cube(ax, cube, 'blue', label='Original')
        transformed = apply_transformation(cube, matrix)
        plot_cube(ax, transformed, color, label=title)
        ax.set_title(title); ax.axis('equal'); ax.legend()
    plt.tight_layout(); plt.show()

if __name__ == "__main__":
    main()




# file: exp9_face.py
# Window title: "Face Drawing"
# Run: python exp9_face.py

import turtle

pen = turtle.Turtle()
pen.speed(5)

def eye(col, rad):
    pen.down()
    pen.fillcolor(col)
    pen.begin_fill()
    pen.circle(rad)
    pen.end_fill()
    pen.up()

pen.fillcolor('yellow')
pen.begin_fill()
pen.circle(100)
pen.end_fill()
pen.up()

pen.goto(-40, 120)
eye('white', 15)
pen.goto(-37, 125)
eye('black', 5)

pen.goto(40, 120)
eye('white', 15)
pen.goto(40, 125)
eye('black', 5)

pen.goto(-40, 85)
pen.down()
pen.right(90)
pen.circle(40, 180)
pen.up()

pen.goto(-10, 45)
pen.down()
pen.right(180)
pen.fillcolor('red')
pen.begin_fill()
pen.circle(10, 180)
pen.end_fill()

pen.hideturtle()
turtle.done()




# file: exp9_hut.py
# Window title: "Hut Drawing"
# Run: python exp9_hut.py

import turtle

t = turtle.Turtle()
t.speed(5)
t.pensize(2)

t.penup()
t.goto(-100, -100)
t.pendown()
t.color("brown")
for _ in range(2):
    t.forward(200); t.left(90)
    t.forward(150); t.left(90)

t.color("darkred")
t.begin_fill()
t.goto(-100, 50)
t.goto(0, 150)
t.goto(100, 50)
t.goto(-100, 50)
t.end_fill()

t.penup()
t.goto(-30, -100)
t.pendown()
t.color("black", "lightblue")
t.begin_fill()
for _ in range(2):
    t.forward(60); t.left(90)
    t.forward(90); t.left(90)
t.end_fill()

t.penup()
t.goto(-80, -20)
t.pendown()
t.color("black", "skyblue")
t.begin_fill()
for _ in range(4):
    t.forward(40); t.left(90)
t.end_fill()

t.penup()
t.goto(40, -20)
t.pendown()
t.begin_fill()
for _ in range(4):
    t.forward(40); t.left(90)
t.end_fill()

t.hideturtle()
turtle.done()




# file: exp9_kite.py
# Window title: "Kite Drawing"
# Run: python exp9_kite.py

import turtle

t = turtle.Turtle()
t.speed(5)
t.pensize(2)

t.color("black", "orange")
t.begin_fill()
t.goto(0, 100)
t.goto(100, 0)
t.goto(0, -150)
t.goto(-100, 0)
t.goto(0, 100)
t.end_fill()

t.color("black")
t.goto(0, -150)
t.penup()
t.goto(-100, 0)
t.pendown()
t.goto(100, 0)

t.penup()
t.goto(0, -150)
t.pendown()
t.color("red")
t.setheading(-90)
for i in range(3):
    t.forward(30)
    t.right(45); t.forward(15)
    t.left(90); t.forward(15)
    t.right(45)

t.hideturtle()
turtle.done()




# file: exp11_triangle_square_circle_animation.py
# Window title: "Triangle–Square–Circle Animation"
# Run: python exp11_triangle_square_circle_animation.py

import turtle, math, time

screen = turtle.Screen()
screen.title("Triangle–Square–Circle Animation")
screen.bgcolor("white")
screen.setup(width=600, height=600)
pen = turtle.Turtle()
pen.speed(0); pen.pensize(3); pen.color("blue"); pen.hideturtle()
turtle.tracer(0,0)

def draw_shape(points):
    pen.clear(); pen.penup(); pen.goto(points[0]); pen.pendown()
    for pt in points[1:]:
        pen.goto(pt)
    pen.goto(points[0])

def interpolate_points(points_start, points_end, t):
    return [((1 - t) * sx + t * ex, (1 - t) * sy + t * ey)
            for (sx, sy), (ex, ey) in zip(points_start, points_end)]

def morph_points(points_start, points_end, steps=60):
    for i in range(steps + 1):
        t = i / steps
        points = interpolate_points(points_start, points_end, t)
        draw_shape(points)
        screen.update()
        time.sleep(0.05)

def duplicate_points(points, target_len):
    n = len(points); result=[]
    for i in range(target_len):
        pos = i * n / target_len
        j = int(pos) % n; next_j = (j + 1) % n; frac = pos - j
        x = (1 - frac) * points[j][0] + frac * points[next_j][0]
        y = (1 - frac) * points[j][1] + frac * points[next_j][1]
        result.append((x,y))
    return result

def main():
    tri_size = 200
    tri_pts = [(0, tri_size / math.sqrt(3)), (-tri_size/2, -tri_size/(2*math.sqrt(3))), (tri_size/2, -tri_size/(2*math.sqrt(3)))]
    sq_size = 200
    square_pts = [(-sq_size/2, sq_size/2),(-sq_size/2,-sq_size/2),(sq_size/2,-sq_size/2),(sq_size/2,sq_size/2)]
    circle_points_count = 60; r = sq_size/2
    circle_pts = [(r * math.cos(2 * math.pi * i / circle_points_count), r * math.sin(2 * math.pi * i / circle_points_count)) for i in range(circle_points_count)]
    tri_pts_dup = tri_pts + [tri_pts[-1]]
    morph_points(tri_pts_dup, square_pts, steps=60)
    time.sleep(1)
    square_pts_dup = duplicate_points(square_pts, circle_points_count)
    morph_points(square_pts_dup, circle_pts, steps=80)
    time.sleep(1)
    draw_shape(circle_pts)
    screen.update()
    turtle.done()

if __name__ == "__main__":
    main()




# file: exp12_rotating_arrow_in_circle.py
# Window title: "Rotating Arrow Animation"
# Run: python exp12_rotating_arrow_in_circle.py

import turtle, time, math

screen = turtle.Screen()
screen.title("Rotating Arrow Animation")
screen.setup(600, 600)
screen.tracer(0, 0)

circle_pen = turtle.Turtle(); circle_pen.hideturtle(); circle_pen.pensize(3); circle_pen.color("blue")
radius = 100
circle_pen.penup(); circle_pen.goto(0, -radius); circle_pen.pendown(); circle_pen.circle(radius)
arrow_pen = turtle.Turtle(); arrow_pen.hideturtle(); arrow_pen.pensize(3); arrow_pen.color("blue")
padding = 20; arrow_length = radius - padding

def draw_arrow(angle):
    arrow_pen.clear()
    arrow_pen.penup(); arrow_pen.goto(0,0); arrow_pen.setheading(angle); arrow_pen.pendown()
    arrow_pen.forward(arrow_length)
    arrow_pen.right(150); arrow_pen.forward(20); arrow_pen.backward(20)
    arrow_pen.left(300); arrow_pen.forward(20); arrow_pen.backward(20)

angle = 0
try:
    while True:
        draw_arrow(angle)
        screen.update()
        angle = (angle + 3) % 360
        time.sleep(0.02)
except turtle.Terminator:
    pass
