import turtle

# Setup screen
screen = turtle.Screen()
screen.title("Kite Drawing")
screen.setup(width=600, height=400)
screen.bgcolor("#87CEEB")  # Sky blue

t = turtle.Turtle()
t.speed(5)
t.pensize(2)
t.hideturtle()

# Colors
KITE_COLOR = "red"
TAIL_COLOR = "blue"
STRING_COLOR = "black"

def draw_diamond(center_x, center_y, size, fill_color):
    # Calculate diamond points
    points = [
        (center_x, center_y + size),    # top
        (center_x + size, center_y),    # right
        (center_x, center_y - size),    # bottom
        (center_x - size, center_y)     # left
    ]
    t.penup()
    t.goto(points[-1])
    t.pendown()
    t.fillcolor(fill_color)
    t.pencolor(STRING_COLOR)
    t.begin_fill()
    for point in points:
        t.goto(point)
    t.goto(points[0])
    t.end_fill()

def draw_string(center_x, center_y, length):
    t.penup()
    t.goto(center_x, center_y)
    t.pendown()
    t.pencolor(STRING_COLOR)
    t.goto(center_x, center_y - length)

def draw_tail(center_x, start_y, length, spacing, segments):
    for i in range(segments):
        base_x = center_x
        base_y = start_y - i * spacing

        # Draw small sideways triangle (tail segment)
        t.penup()
        t.goto(base_x, base_y)
        t.pendown()

        color = TAIL_COLOR if i % 2 == 0 else KITE_COLOR
        t.fillcolor(color)
        t.pencolor(STRING_COLOR)

        t.begin_fill()
        t.goto(base_x - 10, base_y - 15)
        t.goto(base_x + 10, base_y - 15)
        t.goto(base_x, base_y)
        t.end_fill()

# Draw kite
center_x = 0
center_y = 50
size = 50

draw_diamond(center_x, center_y, size, KITE_COLOR)
draw_string(center_x, center_y - size, 100)
draw_tail(center_x, center_y - size - 20, 20, 20, 5)

turtle.done()
