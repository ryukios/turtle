from turtle import Turtle, Screen
import random

screen = Screen()
screen.colormode(255)

tim = Turtle()
tim.shape("turtle")
tim.color("red")
tim.speed(50)
tim.pensize(5)
side = 3

def get_random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

for z in range (100): # controla angulo e a quantidade de lados
    angle = 90
    tim.color(get_random_color())
    for s in range(side): # controla o desenho
        direction = random.choice([90,180, 270, 360])
        tim.right(direction)
        tim.forward(10)









screen.exitonclick()