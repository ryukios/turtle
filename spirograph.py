from turtle import Turtle, Screen
import random

screen = Screen()
screen.colormode(255)

tim = Turtle()
tim.shape("turtle")
tim.color("red")
tim.speed(20)
tim.pensize(1)

def get_random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)
for z in range (36):

    tim.color(get_random_color())
    tim.circle(100)  # Draws a circle with a radius of 100 units
    tim.left(10)


screen.exitonclick()