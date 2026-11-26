import turtle, math, random
def randomCord():
    while True: 
        x = random.random()
        y = random.random()
        if x == 0 or y == 0:
            continue
        elif y >= math.tan(math.radians(60))*x:
            continue
        elif y >= math.tan(math.radians(60))*(1-x):
            continue
        else:
            return (x,y)
## Define corners coords
c = [(0,0),(1,0),(math.cos(math.radians(60)),math.sin(math.radians(60)))]
## Draw triangle
screen = turtle.Screen()
screen.setworldcoordinates(0, 0, 1, 1)
p = turtle.Turtle()
turtle.tracer(0) 
p.speed(0)
p.penup()
p.goto(0,0)
p.pendown()
p.goto(1,0)
p.goto(math.cos(math.radians(60)),math.sin(math.radians(60)))
p.goto(0,0)
## go to random point in triangle
u = randomCord()
p.penup()
p.goto(u)
p.pendown()
##pick next corner
i = 0
while True:
    i+=1
    n = random.randint(0,2)
    halfway = ((u[0] + c[n][0]) / 2, (u[1] + c[n][1]) / 2)
    u = halfway
    p.penup()
    p.goto(halfway)
    p.dot(1)
    if i == 100000:
        turtle.update()
        break
