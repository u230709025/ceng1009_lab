import turtle

# -- setup --

wn = turtle.Screen()
wn.bgcolor("lightgreen")

tess = turtle.Turtle()

# -- functions --

def drawPoly(someturtle, somesides, somesize):
    angle = 360 / somesides
    for i in range(0, somesides):
        someturtle.forward(somesize)
        someturtle.left(angle)

def drawSpiral(someturtle, angle):
    size = 1
    for i in range(100):
        someturtle.forward(size)
        someturtle.right(angle)
        size += 2

def drawEquitriangle(someturtle, somesize):
    drawPoly(someturtle, 3, somesize)

def drawStar(someturtle, size):
    for i in range(5):
        someturtle.forward(size)
        someturtle.right(144)

def drawSprite(someturtle, legs, length):
    angle = 360 / legs
    for i in range(legs):
        someturtle.forward(length)
        someturtle.backward(length)
        someturtle.left(angle)

# -- excercises --

# Excersize 1
# tess.pensize(3)
# tess.pencolor("hotpink")
# drawPoly(tess, 8, 50)

# Excersize 2
# tess.pencolor("blue")
# for i in range(20):
#     drawPoly(tess, 4, 100)
#     tess.left(18)

# Excersize 3
# tess.pencolor("blue")
# tess.penup()
# tess.goto(-150, 0)
# tess.pendown()
# drawSpiral(tess, 90)

# tess.penup()
# tess.goto(150, 0)
# tess.pendown()
# drawSpiral(tess, 89)

# Excersize 4
# drawEquitriangle(tess, 100)

# I AM ASSIGNING MYSELF THE TASK TO WRITE A FUNCTION TO DRAW ANY TRIANGLE
import math
import turtle

turt = turtle.Turtle()
screen = turtle.Screen()

import math
import turtle

turt = turtle.Turtle()
screen = turtle.Screen()

def drawTriangle(t):
    side1 = int(input("Enter the length of side1: "))
    side2 = int(input("Enter the length of side2: "))
    side3 = int(input("Enter the length of side3: "))

    if (side1 >= side2 + side3) or (side2 >= side1 + side3) or (side3 >= side2 + side1):
        print("Given sides are not a real triangle.")
    else:
        # Law of Cosines to find the interior angle between side1 and side2 (opposite side3)
        cos_angle1_2 = (side1**2 + side2**2 - side3**2) / (2 * side1 * side2)
        angle1_2 = math.degrees(math.acos(cos_angle1_2))

        # Interior angle between side2 and side3 (opposite side1)
        cos_angle2_3 = (side2**2 + side3**2 - side1**2) / (2 * side2 * side3)
        angle2_3 = math.degrees(math.acos(cos_angle2_3))

        # Turtle turns by the exterior angle (180 - interior angle)
        t.forward(side1)
        t.right(180 - angle1_2)

        t.forward(side2)
        t.right(180 - angle2_3)

        t.forward(side3)

    screen.exitonclick()

drawTriangle(turt)

    
# Excercise 5
# tess.color("hotpink")
# for i in range(5):
#    drawStar(tess, 50)
#    tess.penup()
#    tess.forward(200)
#    tess.right(144)
#    tess.pendown()

# Excercise 6
# drawSprite(tess, 15, 120)

# -- finish -- 
# wn.exitonclick()  