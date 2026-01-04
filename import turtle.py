import turtle
def koch_curve(t, level, size):
    if level == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, level - 1, size / 3)
            t.left(angle)

def draw_koch_curve(level, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)  
    t.penup()
    t.goto(-size / 2, 0)
    t.pendown()
    for _ in range(3):
        koch_curve(t, level, size)
        t.right(120)

    window.mainloop()


while True:
    level=input("enter level you need which 4 or less: ")
    if level.isdigit():
        level=int(level)
        if level <=4:
            draw_koch_curve(level)
            break
        else:
            print("sorry, level too big")

    else:
        print("Numbers only. Try again.")
