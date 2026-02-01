# Use the turtle library to create the following polygons: equilateral triangle, rectangle, hexagon

import turtle
import math

# Equilateral Triangle
triangle = turtle.Screen()
triangle.setup(600, 600)
turtle.title("Equilateral Triangle")
triangle.bgcolor("green")
#------------------------------#
turtle.pendown()
turtle.fillcolor("red")
turtle.begin_fill()
for i in range(3):
    turtle.left(120)
    turtle.forward(100)
turtle.end_fill()
turtle.done



# Rectangle
rectangle = turtle.Screen()
rectangle.setup(600, 600)
turtle.title("Rectangle")
rectangle.bgcolor("blue")
#------------------------------#
turtle.pendown()
turtle.fillcolor("orange")
turtle.begin_fill()
for i in range(2):
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(50)
    turtle.right(90)
turtle.end_fill()
turtle.done


# Hexagon
hexagon = turtle.Screen()
hexagon.setup(600, 600)
turtle.title("Hexagon")
hexagon.bgcolor("purple")
#------------------------------#
turtle.penup()
turtle.left(90)
turtle.forward(150)
turtle.pendown()
turtle.fillcolor("yellow")
turtle.begin_fill()
for i in range(6):
    turtle.right(60)
    turtle.forward(70)
turtle.end_fill()
turtle.done