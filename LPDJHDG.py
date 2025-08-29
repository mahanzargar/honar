import turtle
t=turtle.Pen()
t.speed(0)
t.color('orange')
t.shape('turtle')
t.begin_fill()
for x in range(4):
    for x in range(0,50):
        t.circle(x*2)
        
    t.lt(90)
t.end_fill()
