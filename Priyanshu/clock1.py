import turtle
import time

# Setup screen
screen = turtle.Screen()
screen.setup(600, 600)
screen.title("Clock Arrow Hand with Triangle at Center")
screen.bgcolor("white")
screen.tracer(0)

# Draw clock face
clock = turtle.Turtle()
clock.hideturtle()
clock.speed(0)
clock.pensize(3)
radius = 150
clock.penup()
clock.goto(0, -radius)
clock.pendown()
clock.circle(radius)

# Create turtle for arrow hand
hand = turtle.Turtle()
hand.hideturtle()
hand.speed(0)
hand.pensize(5)
hand.color("blue")

def draw_arrow_hand(angle, length):
    hand.clear()
    hand.penup()
    hand.goto(0, 0)
    hand.setheading(angle)
    
    tip_size = 20
    # Draw triangle at center pointing outward
    hand.fillcolor("blue")
    hand.begin_fill()
    
    hand.left(90)
    hand.pendown()
    hand.forward(tip_size / 2)
    hand.right(150)
    hand.forward(tip_size)
    hand.right(120)
    hand.forward(tip_size)
    hand.right(150)
    hand.forward(tip_size / 2)
    
    hand.end_fill()
    hand.penup()
    
    # Move to tip of triangle to start line
    hand.goto(0, 0)
    hand.setheading(angle)
    hand.forward(tip_size)
    
    # Draw the line from tip of triangle outward
    hand.pendown()
    hand.forward(length)

# Length of line after the triangle tip
hand_length = radius - 40

angle = 90  # Start pointing upwards

while True:
    draw_arrow_hand(angle, hand_length)
    screen.update()
    angle = (angle - 6) % 360  # Rotate clockwise by 6 degrees
    time.sleep(0.1)
