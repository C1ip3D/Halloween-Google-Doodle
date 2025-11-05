import turtle
import random
import time

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CAT_Y_POSITION = -250
GHOST_SPAWN_Y = 280
GHOST_SPEED = 2
GHOST_SPAWN_INTERVAL = 2.0

# Game state
score = 0
ghosts = []  # List of ghost
last_spawn_time = 0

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


def create_ghost(letter):
    """Create a new ghost with a random letter"""
    ghost_turtle = turtle.Turtle()
    ghost_turtle.shape("ghost.gif")
    ghost_turtle.penup()
    ghost_turtle.speed(0)
    
    # Create separate turtle for letter display
    letter_turtle = turtle.Turtle()
    letter_turtle.hideturtle()
    letter_turtle.penup()
    letter_turtle.speed(0)
    letter_turtle.color("yellow")
    
    x = random.randint(-350, 350)
    y = GHOST_SPAWN_Y
    
    ghost = {
        'turtle': ghost_turtle,
        'letter_turtle': letter_turtle,
        'letter': letter,
        'x': x,
        'y': y
    }
    
    ghosts.append(ghost)
    return ghost


def draw_ghost(ghost):
    """Display ghost using image and show letter above it"""
    t = ghost['turtle']
    letter_t = ghost['letter_turtle']
    x = ghost['x']
    y = ghost['y']
    letter = ghost['letter']
    
    # Position ghost image
    t.goto(x, y)
    t.showturtle()
    
    # Clear and redraw letter above ghost
    letter_t.clear()
    letter_t.goto(x, y + 40)
    letter_t.write(letter, align="center", font=("Arial", 24, "bold"))


def handle_key_press(key):
    """Handle letter key press to defeat ghosts"""
    global score
    
    # Find first ghost with matching letter
    for i, ghost in enumerate(ghosts):
        if ghost['letter'] == key.upper():
            # Remove ghost
            ghost['turtle'].hideturtle()
            ghost['letter_turtle'].clear()
            ghost['letter_turtle'].hideturtle()
            ghosts.pop(i)
            score += 10
            return


def game_loop():
    """Main game loop - handles spawning and movement"""
    global last_spawn_time
    
    current_time = time.time()
    
    # Spawn new ghost every 2 seconds
    if current_time - last_spawn_time >= GHOST_SPAWN_INTERVAL:
        letter = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        create_ghost(letter)
        last_spawn_time = current_time
    
    # Move ghosts downward
    for ghost in ghosts:
        ghost['y'] -= GHOST_SPEED
        draw_ghost(ghost)
    
    screen.update()
    
    screen.ontimer(game_loop, 16)


# Setup keyboard listeners for all letter keys
for letter in "abcdefghijklmnopqrstuvwxyz":
    screen.onkeypress(lambda l=letter: handle_key_press(l), letter)

screen.listen()

# Initialize spawn timer
last_spawn_time = time.time()

# Start game loop
game_loop()

screen.mainloop()

