import turtle
import time

# Setup screen
screen = turtle.Screen()
screen.setup(600, 600)
screen.title("Clock Hand Inside Circle with Triangle Tip - Clockwise")
screen.bgcolor("white")
screen.tracer(0)

# Draw the clock face
clock = turtle.Turtle()
clock.hideturtle()
clock.speed(0)
clock.pensize(3)
radius = 150
clock.penup()
clock.goto(0, -radius)
clock.pendown()
clock.circle(radius)

# Create a turtle for the hand
hand = turtle.Turtle()
hand.hideturtle()
hand.speed(0)
hand.pensize(5)
hand.color("red")

def draw_hand(angle, length):
    hand.clear()
    hand.penup()
    hand.goto(0, 0)
    hand.setheading(angle)
    hand.pendown()

    # Draw the line part of the hand
    hand.forward(length)

    # Draw the triangle tip
    tip_size = 15  # size of the triangle
    hand.fillcolor("red")
    hand.begin_fill()

    # Draw triangle at the tip
    hand.right(150)
    hand.forward(tip_size)
    hand.right(120)
    hand.forward(tip_size)
    hand.right(120)
    hand.forward(tip_size)

    hand.end_fill()

# Length of hand is a bit less than radius to stay inside circle
hand_length = radius - 20

# Animation loop
angle = 90  # Start pointing up
while True:
    draw_hand(angle, hand_length)
    screen.update()
    angle = (angle - 6) % 360  # Rotate 6 degrees clockwise per frame
    time.sleep(0.1)
