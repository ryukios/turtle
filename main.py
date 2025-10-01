from turtle import Turtle, Screen
import random

screen = Screen()
screen.colormode(255)

tim = Turtle()
tim.shape("turtle")
tim.color("red")
side = 3



def get_random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

for z in range (10): # controla angulo e a quantidade de lados
    angle = 360 / side
    tim.color(get_random_color())
    for s in range(side): # controla o desenho

        tim.forward(100)
        tim.right(angle)

    side += 1






screen.exitonclick()