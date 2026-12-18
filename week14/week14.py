# # first and second exercise
#
# infile = open("studentdata.txt","r")
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = []
#     for item in values[1:]:
#         scores.append(int(item))
#
#     print(name, "avg:", sum(scores) / len(scores))
#     print(name, "min:",min(scores),"max:",max(scores))
#
# infile.close()
import sys


# #3. exercise
#
# import turtle
# wn = turtle.Screen()
# sai = turtle.Turtle()
# wn.setup(660,460)
# wn.setworldcoordinates(-260,-260,400,200)
# sai.speed(0)
# sai.hideturtle()
# infile = open("mystery.txt","r")
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     if values[0] == "UP":
#         sai.up()
#     elif values[0] == "DOWN":
#         sai.down()
#     else:
#         x = int(values[0])
#         y = int(values[1])
#         sai.goto(x,y)
# infile.close()
# wn.exitonclick()
#
# # 4. exercise
# outfile = open("userfile.txt","w")
# for i in range(5):
#     num = input("Please give me number:"+ str(i+1)+": ")
#     outfile.write(num+"\n")
# outfile.close()
#
# infile = open("userfile.txt","r")
# total = 0
# for line in infile:
#     total += int(line)
# infile.close()
# print("The sum is:",total)

# #exercise5
# def count_word(filename, target):
#     count = 0
#     infile = open(filename, 'r')
#     for line in infile:
#         for word in line.split():
#             word = word.strip('.,!?;:"()')
#             if word == target:
#                 count += 1
#     infile.close()
#     return count
# print("'Python' appears:",count_word("python_text.txt", "Python"))

# #exercise6
# infile = open('students.txt', 'r')
# students = []
# for line in infile:
#     students.append(line)
# infile.close()
# students.sort()
# outfile = open('sorted_students.txt', 'w')
# for student in students:
#     outfile.write(student)
# outfile.close()
#
# #exercise7
#
# def remove_blank_lines(source, destination):
#     infile = open(source, 'r')
#     outfile = open(destination, 'w')
#     kept = 0
#     for line in infile:
#         if line.strip() != '':
#             outfile.write(line)
#             kept += 1
#     infile.close()
#     outfile.close()
#     return kept
#
# lines_kept = remove_blank_lines("messy.txt", "good.txt")
# print("Kept",lines_kept,"lines. good.txt now contains:")
# check = open("good.txt", "r")
# print(check.read())
# check.close()

#
# # # #exercise8 myself
# #
# def filter_even(filename):
#     infile = open(filename, 'r')
#     for line in infile:
#         for word in line.split():
#             if int(word) %2 == 0:
#                 print(word)
#     infile.close()
#
# filter_even('values.txt')

# def filter_even(filename):
#     with open(filename, "r") as file:
#         for line in file:
#             for item in line.split():
#                 number = int(item)
#                 if number % 2 == 0:
#                     print(item)
# filter_even("values.txt")