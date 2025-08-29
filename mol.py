import turtle
t=turtle.Pen()
t.speed(0)
t.color('orange')
t.shape('turtle')
t.begin_fill()
for x in range(3):
    for x in range(50):
        t.circle(x*2)
        t.lt(10)
