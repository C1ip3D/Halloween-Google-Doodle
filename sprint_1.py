import turtle

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CAT_Y_POSITION = -250

# Game state
score = 0

# Setup screen
screen = turtle.Screen()
screen.setup(WINDOW_WIDTH, WINDOW_HEIGHT)
screen.bgcolor("black")
screen.tracer(0)

# Register image shapes - must be a gif (turtle requirement)
screen.register_shape("cat.gif")
screen.register_shape("ghost.gif")

# Score display turtle
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.goto(-350, 250)

# Cat turtle
cat_turtle = turtle.Turtle()
cat_turtle.shape("cat.gif")
cat_turtle.penup()
cat_turtle.speed(0)
cat_turtle.goto(0, CAT_Y_POSITION)
cat_turtle.showturtle()

# Score display
score_pen.write(f"Score: {score}", align="left", font=("Arial", 20, "normal"))

screen.update()
screen.mainloop()

