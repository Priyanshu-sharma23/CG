

import turtle
import math
import time

screen = turtle.Screen()
screen.title("Smiling Face with Points Marked")
screen.setup(width=500, height=500)
screen.bgcolor("#87CEEB")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(4)

FACE_COLOR = "yellow"
EYE_COLOR = "black"
MOUTH_COLOR = "black"
POINT_COLOR = "red"

center_x = 0
center_y = -50
face_radius = 150

def draw_circle(turtle_obj, x, y, radius, color):
    turtle_obj.penup()
    turtle_obj.goto(x, y - radius)
    turtle_obj.pendown()
    turtle_obj.fillcolor(color)
    turtle_obj.begin_fill()
    turtle_obj.circle(radius)
    turtle_obj.end_fill()

def draw_eye(turtle_obj, x, y, radius):
    # Draw eye circle
    draw_circle(turtle_obj, x, y, radius, EYE_COLOR)
    # Draw red dot at eye center
    turtle_obj.penup()
    turtle_obj.goto(x, y)
    turtle_obj.dot(8, POINT_COLOR)

def draw_point(turtle_obj, x, y):
    turtle_obj.penup()
    turtle_obj.goto(x, y)
    turtle_obj.dot(8, POINT_COLOR)

def draw_smiling_face(turtle_obj, smile_width):
    turtle_obj.clear()
    
    # Draw face
    draw_circle(turtle_obj, center_x, center_y, face_radius, FACE_COLOR)
    
    # Eyes positions
    eye_radius = face_radius // 8
    eye_x_offset = face_radius // 3
    eye_y_offset = face_radius // 4
    
    # Left eye
    left_eye_x = center_x - eye_x_offset
    left_eye_y = center_y + eye_y_offset
    draw_eye(turtle_obj, left_eye_x, left_eye_y, eye_radius)
    
    # Right eye
    right_eye_x = center_x + eye_x_offset
    right_eye_y = center_y + eye_y_offset
    draw_eye(turtle_obj, right_eye_x, right_eye_y, eye_radius)
    
    # Draw mouth arc
    mouth_x = center_x - smile_width // 2
    mouth_y = center_y - face_radius // 3
    radius = smile_width * 2 / 3
    
    turtle_obj.penup()
    turtle_obj.goto(mouth_x, mouth_y)
    
    # Mark start point of arc
    draw_point(turtle_obj, mouth_x, mouth_y)
    
    turtle_obj.setheading(-60)
    turtle_obj.pensize(4)
    turtle_obj.pencolor(MOUTH_COLOR)
    turtle_obj.pendown()
    turtle_obj.circle(radius, 120)
    
    # Calculate end point of arc
    # The arc is 120 degrees from heading -60, radius known
    # Using basic circle parametric formulas:
    angle_rad = math.radians(-60 + 120)  # End angle in degrees -> radians
    end_x = mouth_x + radius * math.cos(angle_rad)
    end_y = mouth_y + radius * math.sin(angle_rad)
    
    # Mark end point of arc
    draw_point(turtle_obj, end_x, end_y)

# Smile width fixed for demonstration
smile_width = 110

draw_smiling_face(t, smile_width)
screen.update()

screen.mainloop()
