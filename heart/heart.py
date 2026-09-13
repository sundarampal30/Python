import turtle
import math
import random

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")

# Turtle setup
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)

# Colors
colors = [
    "red",
    "blue",
    "lime",
    "yellow",
    "cyan",
    "magenta",
    "orange",
    "pink",
]

# Draw heart
for i in range(120):
    t.penup()
    t.goto(0, 0)

    # Angle
    angle = i * (math.pi * 2) / 120

    # Heart curve equation
    x = 16 * (math.sin(angle) ** 3) * 12
    y = (
        13 * math.cos(angle)
        - 5 * math.cos(3 * angle)
        - math.cos(4 * angle)
    ) * 12

    # Random color
    c = random.choice(colors)
    t.color(c)

    # Draw line
    t.pendown()
    t.goto(x, y)

    # Create star effect
    for _ in range(8):
        t.forward(6)
        t.backward(6)
        t.right(45)

# Keep window open
turtle.done()