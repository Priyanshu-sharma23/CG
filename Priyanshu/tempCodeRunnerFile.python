import turtle

# Set up the screen
screen = turtle.Screen()
screen.title("Smiley Face")

# Create turtle
t = turtle.Turtle()
t.speed(5)
t.pensize(3)

# Draw face (circle)
t.penup()
t.goto(0, -100)  # Move turtle to starting point
t.pendown()
t.fillcolor("yellow")
t.begin_fill()
t.circle(100)
t.end_fill()

# Draw left eye
t.penup()
t.goto(-40, 35)
t.pendown()
t.fillcolor("black")
t.begin_fill()
t.circle(15)
t.end_fill()

# Draw right eye
t.penup()
t.goto(40, 35)
t.pendown()
t.begin_fill()
t.circle(15)
t.end_fill()

# Draw smile
t.penup()
t.goto(-60, -20)
t.pendown()
t.pensize(5)
t.setheading(-60)
t.circle(70, 120)  # Draw an arc for the smile

# Hide turtle and display window
t.hideturtle()
turtle.done()
