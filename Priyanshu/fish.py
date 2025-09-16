import turtle
import time

# Setup screen
screen = turtle.Screen()
screen.title("Moving Fish")
screen.setup(width=800, height=400)
screen.bgcolor("#0096FF")  # Water blue
screen.tracer(0)  # Manual screen update for smooth animation

t = turtle.Turtle()
t.hideturtle()
t.pensize(2)
t.speed(0)

# Colors
FISH_BODY_COLOR = "#FFA500"  # Orange
FISH_FIN_COLOR = "#FF6400"   # Darker orange
FISH_EYE_COLOR = "black"
HIGHLIGHT_COLOR = "white"

def draw_ellipse(turtle_obj, x, y, width, height, color):
    turtle_obj.penup()
    turtle_obj.goto(x, y - height // 2)
    turtle_obj.setheading(0)
    turtle_obj.fillcolor(color)
    turtle_obj.begin_fill()
    for _ in range(2):
        turtle_obj.circle(width // 2, 90)
        turtle_obj.circle(height // 2, 90)
    turtle_obj.end_fill()

def draw_triangle(turtle_obj, points, color):
    turtle_obj.penup()
    turtle_obj.goto(points[0])
    turtle_obj.pendown()
    turtle_obj.fillcolor(color)
    turtle_obj.begin_fill()
    for point in points[1:] + [points[0]]:
        turtle_obj.goto(point)
    turtle_obj.end_fill()

def draw_circle(turtle_obj, x, y, radius, color):
    turtle_obj.penup()
    turtle_obj.goto(x, y - radius)
    turtle_obj.pendown()
    turtle_obj.fillcolor(color)
    turtle_obj.begin_fill()
    turtle_obj.circle(radius)
    turtle_obj.end_fill()

def draw_fish(turtle_obj, x, y):
    turtle_obj.clear()
    
    # Body (ellipse)
    draw_ellipse(turtle_obj, x, y, 120, 60, FISH_BODY_COLOR)
    
    # Tail (triangle)
    tail_points = [(x - 60, y), (x - 100, y - 20), (x - 100, y + 20)]
    draw_triangle(turtle_obj, tail_points, FISH_FIN_COLOR)
    
    # Top fin (triangle)
    top_fin_points = [(x - 10, y + 30), (x + 20, y + 50), (x + 50, y + 30)]
    draw_triangle(turtle_obj, top_fin_points, FISH_FIN_COLOR)
    
    # Eye (circle) — positioned to join fish body smoothly
    draw_circle(turtle_obj, x + 35, y + 10, 8, FISH_EYE_COLOR)
    
    # Eye highlight (small white circle)
    draw_circle(turtle_obj, x + 40, y + 14, 4, HIGHLIGHT_COLOR)

x_pos = -200
y_pos = 0

running = True

def on_close():
    global running
    running = False

# Handle window close event to avoid errors
screen.getcanvas().winfo_toplevel().protocol("WM_DELETE_WINDOW", on_close)

while running:
    draw_fish(t, x_pos, y_pos)
    x_pos += 5
    if x_pos > 400:
        x_pos = -200
    screen.update()
    time.sleep(0.03)

screen.bye()
