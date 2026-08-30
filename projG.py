import turtle

turtle.title('My first project')
turtle.speed(15) # 15 is very many, I know
turtle.bgcolor('black')
r, g, b = (255, 0, 0)

for i in range(255*2): # 255*2=510, but I write 255*2 because you can see color change sequence
    turtle.colormode(255)
    if i < 255//3:
        g += 3
    elif i < 255*2//3:
        r -= 3
    elif i < 255:  # 10-21 it is color change sequence
        b += 3
    elif i < 255*4//3:
        g -=3
    elif i < 255*5//3:
        r += 3
    else:
        b -= 3


    turtle.fd(50 + i)
    turtle.rt(91)
    turtle.pencolor(r,g,b)

turtle.done()
turtle.exitonclick() 
