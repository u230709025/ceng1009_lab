# #exercise1
# def fizzbuzz(n):
#     for i in range(1,n+1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#         elif i% 3 == 0:
#             print("Fizz")
#         elif i% 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
#
# fizzbuzz(16)



# # exercise2
# def digit_sum(n):
#     sum=0
#     while n>0:
#         sum= sum + n%10
#         n=n//10
#     return sum
# print(digit_sum(1234))
# # exercise3
#
# def alternate_case(s):
#     new_s =""
#     for char in range(len(s)):
#         if char % 2 == 0:
#              new_s = new_s + s[char].upper()
#         else:
#             new_s= new_s + s[char].lower()
#     print(new_s)
#
# alternate_case("hello world")

# # exercise4
# import turtle
# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.fd(length)
#         t.left(360/sides)
#
#
# t = turtle.Turtle()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t.pensize(3)
# color_list = ["red","yellow","blue"]
# for i in range(3):
#     t.penup()
#     t.goto(-150+i*120,0)
#     t.pendown()
#     t.color(color_list[i])
#     draw_polygon(t, i+3, 60)
#
# wn.exitonclick()

# # exercise 5
# import turtle
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# t = turtle.Turtle()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i*70,-25)
#     if i % 2 == 0:
#         filled_square(t, 50, "red")
#     else:
#         filled_square(t, 50, "blue")
#
# wn.exitonclick()

# # exercise6
# import turtle
# def  draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
# t = turtle.Turtle()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t.pensize(2)
# for i in range(12):
#     draw_square(t, 80)
#     t.left(30)
#
# wn.exitonclick()

# # exercise7_mine
# import turtle
# def draw_square(t,size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# def draw_a_line_1(t):
#     for i in range(6):
#         if i %2 ==0:
#             t.begin_fill()
#             draw_square(t, 50)
#             t.end_fill()
#             t.penup()
#             t.fd(50)
#             t.pendown()
#         else:
#             draw_square(t, 50)
#             t.penup()
#             t.fd(50)
#             t.pendown()
#
# def draw_a_line_2(t):
#     for i in range(6):
#         if i %2 !=0:
#             t.begin_fill()
#             draw_square(t, 50)
#             t.end_fill()
#             t.penup()
#             t.fd(50)
#             t.pendown()
#         else:
#             draw_square(t, 50)
#             t.penup()
#             t.fd(50)
#             t.pendown()
#
# t = turtle.Turtle()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# nav = 0
# for i in range(3):
#     draw_a_line_1(t)
#     t.penup()
#     nav = nav + 50
#     t.goto(0,nav)
#     t.pendown()
#     draw_a_line_2(t)
#     t.penup()
#     nav = nav + 50
#     t.goto(0, nav )
#     t.pendown()
#
# wn.exitonclick()

# # exercise7_lecture
# import turtle
# def draw_square(t,size,filled):
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
#
# wn= turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# size = 40
#
# for row in range(6):
#     for col in range(6):
#             t.penup()
#             t.goto(-120 + col*size, -120 + row*size)
#             t.pendown()
#             draw_square(t,size,(row+col)%2==0)
#
# wn.exitonclick()
