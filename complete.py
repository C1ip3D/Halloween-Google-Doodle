import turtle
import random
import time
import math
 #https://www.vexels.com/png-svg/preview/249509/ghost-color-stroke
# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CAT_Y_POSITION = -250
GHOST_SPAWN_Y = 280
GHOST_SPEED = 2
GHOST_SPAWN_INTERVAL = 2.0  # seconds between ghost spawns
SPEED_INCREASE_INTERVAL = 10.0  # seconds between speed increases
SPEED_INCREASE_AMOUNT = 2  # amount to increase speed by

# Game state
score = 0
game_over = False
ghosts = []  # List of ghost dictionaries: {turtle, letter_turtle, letter, x, y}
last_spawn_time = 0
last_key_press = None
game_start_time = 0

# Setup screen
screen = turtle.Screen()
screen.setup(WINDOW_WIDTH, WINDOW_HEIGHT)
screen.bgcolor("black")
screen.tracer(0)  # Turn off automatic updates for smoother animation

# Register image shapes
screen.register_shape("cat.gif")
screen.register_shape("ghost.gif")

# Create turtle for drawing
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# Score display turtle
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.goto(-350, 250)

# Game over display turtle
game_over_pen = turtle.Turtle()
game_over_pen.hideturtle()
game_over_pen.speed(0)
game_over_pen.color("red")

# Cat turtle
cat_turtle = turtle.Turtle()
cat_turtle.shape("cat.gif")
cat_turtle.penup()
cat_turtle.speed(0)
cat_turtle.goto(0, CAT_Y_POSITION)
cat_turtle.showturtle()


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


def update_score():
    """Update the score display"""
    score_pen.clear()
    score_pen.write(f"Score: {score}", align="left", font=("Arial", 20, "normal"))


def handle_key_press(key):
    """Handle letter key press to defeat ghosts"""
    global score, last_key_press
    if game_over:
        return
    
    last_key_press = key.upper()
    
    # Find first ghost with matching letter
    for i, ghost in enumerate(ghosts):
        if ghost['letter'] == key.upper():
            # Remove ghost
            ghost['turtle'].hideturtle()
            ghost['letter_turtle'].clear()
            ghost['letter_turtle'].hideturtle()
            ghosts.pop(i)
            score += 10
            update_score()
            return


def check_game_over():
    """Check if any ghost has reached the cat"""
    global game_over
    for ghost in ghosts:
        # Calculate distance from ghost to cat
        dx = 0 - ghost['x']  # Cat is at x=0
        dy = CAT_Y_POSITION - ghost['y']  # Cat is at CAT_Y_POSITION
        distance = math.sqrt(dx*dx + dy*dy)
        
        # Ghost reaches cat when within 50 pixels
        if distance <= 50:
            game_over = True
            return True
    return False


def display_game_over():
    """Display game over message"""
    game_over_pen.clear()
    game_over_pen.penup()
    game_over_pen.goto(0, 0)
    game_over_pen.pendown()
    game_over_pen.write("GAME OVER", align="center", font=("Arial", 48, "bold"))
    game_over_pen.penup()
    game_over_pen.goto(0, -50)
    game_over_pen.pendown()
    game_over_pen.write(f"Final Score: {score}", align="center", font=("Arial", 24, "normal"))


def get_current_ghost_speed():
    """Calculate current ghost speed based on elapsed time"""
    if game_start_time == 0:
        return GHOST_SPEED
    
    elapsed_time = time.time() - game_start_time
    # Calculate how many 10-second intervals have passed
    speed_increases = int(elapsed_time / SPEED_INCREASE_INTERVAL)
    # Increase speed by 2 for each interval
    current_speed = GHOST_SPEED + (speed_increases * SPEED_INCREASE_AMOUNT)
    return current_speed


def game_loop():
    """Main game loop"""
    global last_spawn_time, game_over
    
    current_time = time.time()
    
    # Spawn new ghost
    if not game_over and current_time - last_spawn_time >= GHOST_SPAWN_INTERVAL:
        letter = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        create_ghost(letter)
        last_spawn_time = current_time
    
    # Get current ghost speed (increases over time)
    current_speed = get_current_ghost_speed()
    
    # Update and draw ghosts
    for ghost in ghosts[:]:  # Copy list to safely modify
        # Calculate direction from ghost to cat
        dx = 0 - ghost['x']  # Cat is at x=0
        dy = CAT_Y_POSITION - ghost['y']  # Cat is at CAT_Y_POSITION
        
        # Calculate distance
        distance = math.sqrt(dx*dx + dy*dy)
        
        # Normalize direction vector and multiply by current speed
        if distance > 0:
            ghost['x'] += (dx / distance) * current_speed
            ghost['y'] += (dy / distance) * current_speed
        
        draw_ghost(ghost)
        
    # Update score
    update_score()
    
    # Check game over
    if not game_over and check_game_over():
        display_game_over()
    
    screen.update()
    
    if not game_over:
        screen.ontimer(game_loop, 16)  # ~60 FPS


# Setup keyboard listeners
for letter in "abcdefghijklmnopqrstuvwxyz":
    screen.onkeypress(lambda l=letter: handle_key_press(l), letter)

screen.listen()

# Initialize game
update_score()
last_spawn_time = time.time()
game_start_time = time.time()

# Start game loop
game_loop()

screen.mainloop()

