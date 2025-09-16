import turtle

# Setup screen
screen = turtle.Screen()
screen.title("Hut Drawing")
screen.setup(width=600, height=400)
screen.bgcolor("#87CEEB")  # Sky blue

t = turtle.Turtle()
t.speed(1)
t.pensize(2)
t.hideturtle()

def draw_rectangle(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()

def draw_triangle(points, color):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for point in points[1:] + [points[0]]:
        t.goto(point)
    t.end_fill()

# Draw ground
draw_rectangle(-300, -100, 600, 100, "green")

# Draw walls
wall_x, wall_y = -100, 0  # ground level y=0
wall_width, wall_height = 200, 100
draw_rectangle(wall_x, wall_y, wall_width, wall_height, "#D2B48C")  # tan

# Draw roof
roof_points = [(wall_x - 10, wall_y), (wall_x + wall_width + 10, wall_y), (0, wall_y + 80)]
draw_triangle(roof_points, "#8B4513")  # brown

# Draw door
door_width, door_height = 40, 50
door_x = wall_x + (wall_width - door_width) / 2
door_y = wall_y - door_height
draw_rectangle(door_x, door_y, door_width, door_height, "#654321")  # dark brown

turtle.done()
