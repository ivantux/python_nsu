import turtle

xc = int(input())
yc = int(input())
r = int(input())
x = int(input())
y = int(input())

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

t.penup()
t.goto(xc, yc - r)
t.pendown()
t.circle(r)

t.penup()
t.goto(x, y)
t.dot(10, "red")

d = ((x - xc) ** 2 + (y - yc) ** 2) ** 0.5

if d < r:
    ans = "Точка внутри окружности"
elif d > r:
    ans = "Точка вне окружности"
else:
    ans = "Точка лежит на окружности"

t.goto(xc, yc - r - 30)
t.color("red")
t.write(ans, align="center", font=("Arial", 12, "normal"))

turtle.done()