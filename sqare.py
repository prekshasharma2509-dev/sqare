import turtle
turtle.Screen().bgcolor("yellow")
turtle.Screen().setup(500,500)
sqaure = turtle.Turtle()

num_sides = 4
side_length =80
angle = 360.0  / num_sides

for i in range(num_sides):
    sqaure.forward(side_length)
    sqaure.right(angle)
     
turtle.done()
