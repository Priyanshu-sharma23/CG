import turtle
import math
import time

screen = turtle.Screen()
screen.setup(600, 600)
screen.title("Triangle -> Square -> Circle Morphing")
screen.bgcolor("white")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(3)

num_points = 40  # Points used to morph shapes

def lerp(p1, p2, t):
    return (p1[0] + (p2[0] - p1[0]) * t,
            p1[1] + (p2[1] - p1[1]) * t)

def resample_polygon(points, n):
    segments = []
    perimeter = 0
    for i in range(len(points)):
        p1 = points[i]
        p2 = points[(i + 1) % len(points)]
        seg_len = math.dist(p1, p2)
        segments.append((p1, p2, seg_len))
        perimeter += seg_len

    spacing = perimeter / n
    resampled = []
    dist_accum = 0
    seg_index = 0
    seg_p1, seg_p2, seg_len = segments[seg_index]

    for i in range(n):
        target_dist = i * spacing
        while dist_accum + seg_len < target_dist:
            dist_accum += seg_len
            seg_index = (seg_index + 1) % len(segments)
            seg_p1, seg_p2, seg_len = segments[seg_index]
        remain = target_dist - dist_accum
        t_param = remain / seg_len if seg_len != 0 else 0
        x = seg_p1[0] + (seg_p2[0] - seg_p1[0]) * t_param
        y = seg_p1[1] + (seg_p2[1] - seg_p1[1]) * t_param
        resampled.append((x, y))
    return resampled

tri_size = 150
triangle = [
    (0, tri_size),
    (-tri_size * math.sin(math.radians(60)), -tri_size/2),
    (tri_size * math.sin(math.radians(60)), -tri_size/2)
]

square = [
    (-tri_size, tri_size),
    (-tri_size, -tri_size),
    (tri_size, -tri_size),
    (tri_size, tri_size)
]

triangle_pts = resample_polygon(triangle, num_points)
square_pts = resample_polygon(square, num_points)

circle_pts = []
for i in range(num_points):
    angle = 2 * math.pi * i / num_points
    x = tri_size * math.cos(angle)
    y = tri_size * math.sin(angle)
    circle_pts.append((x, y))

def draw_shape(points):
    t.penup()
    t.goto(points[0])
    t.pendown()
    for pt in points[1:]:
        t.goto(pt)
    t.goto(points[0])

def morph(shape1, shape2, steps=60):
    try:
        for step in range(steps + 1):
            t.clear()
            t.pensize(3)
            t.pencolor("blue")
            inter_pts = [lerp(p1, p2, step/steps) for p1, p2 in zip(shape1, shape2)]
            draw_shape(inter_pts)
            screen.update()
            time.sleep(0.02)
    except turtle.Terminator:
        # Happens if the window is closed during drawing
        return False
    return True

def run_animation():
    while True:
        if not morph(triangle_pts, square_pts):
            break
        if not morph(square_pts, circle_pts):
            break
        if not morph(circle_pts, triangle_pts):
            break

try:
    run_animation()
except turtle.Terminator:
    print("Turtle graphics window closed. Exiting program.")
