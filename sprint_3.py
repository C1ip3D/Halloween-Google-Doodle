import turtle
import random
import time
import math

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CAT_Y_POSITION = -250
GHOST_SPAWN_Y = 280
GHOST_SPEED = 2
GHOST_SPAWN_INTERVAL = 2.0
SPEED_INCREASE_INTERVAL = 5.0  # seconds between speed increases
SPEED_INCREASE_AMOUNT = 2  # amount to increase speed by

# Game state
score = 0
game_over = False
ghosts = []  # List of ghost
last_spawn_time = 0
game_start_time = 0
LEADERBOARD_FILE = "leaderboard.txt"
MAX_LEADERBOARD_ENTRIES = 10
player_name = "Player"  # Default player name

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

# Game over display turtle
game_over_pen = turtle.Turtle()
game_over_pen.hideturtle()
game_over_pen.speed(0)
game_over_pen.color("red")

# Leaderboard display turtle
leaderboard_pen = turtle.Turtle()
leaderboard_pen.hideturtle()
leaderboard_pen.speed(0)
leaderboard_pen.color("yellow")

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


def load_leaderboard():
    """Load leaderboard from file, return list of (score, name) tuples"""
    leaderboard = []
    try:
        with open(LEADERBOARD_FILE, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(',')
                    if len(parts) == 2:
                        try:
                            score_val = int(parts[0])
                            name = parts[1]
                            leaderboard.append((score_val, name))
                        except ValueError:
                            continue
    except FileNotFoundError or Exception:
        # File doesn't exist yet or an error occurs, return empty leaderboard
        pass
    
    # Sort by score (descending)
    leaderboard.sort(reverse=True, key=lambda x: x[0])
    return leaderboard


def save_leaderboard(leaderboard):
    """Save leaderboard to file"""
    try:
        with open(LEADERBOARD_FILE, 'w') as f:
            for score_val, name in leaderboard:
                f.write(f"{score_val},{name}\n")
    except Exception:
        # Error saving, but don't crash the game
        pass


def add_to_leaderboard(score_val, name="Player"):
    """Add a score to the leaderboard if it qualifies"""
    leaderboard = load_leaderboard()
    
    leaderboard.append((score_val, name))
    
    # Sort and keep only top scores
    leaderboard.sort(reverse=True, key=lambda x: x[0])
    leaderboard = leaderboard[:MAX_LEADERBOARD_ENTRIES]
    
    save_leaderboard(leaderboard)
    return leaderboard


def display_leaderboard():
    """Display the leaderboard on screen"""
    leaderboard = load_leaderboard()
    
    leaderboard_pen.clear()
    leaderboard_pen.penup()
    leaderboard_pen.goto(170, 200)
    leaderboard_pen.write("LEADERBOARD", align="left", font=("Arial", 18, "bold"))
    
    y_offset = 170
    for i, (score_val, name) in enumerate(leaderboard[:5], 1):  # Show top 5
        leaderboard_pen.penup()
        leaderboard_pen.goto(250, y_offset - (i * 30))
        leaderboard_pen.write(f"{i}. {name}: {score_val}", align="left", font=("Arial", 14, "normal"))


def ghost_distance(ghost):
    """Calculate the direction vector and distance from ghost to cat Used AI to figure out the math from 113-115"""
    dx = 0 - ghost['x']
    dy = CAT_Y_POSITION - ghost['y']
    distance = math.sqrt(dx*dx + dy*dy)
    return dx, dy, distance


def handle_key_press(key):
    """Handle letter key press to defeat ghosts"""
    global score, ghosts
    if game_over:
        return
    
    key_upper = key.upper()
    
    # Find first ghost with matching letter
    for i, ghost in enumerate(ghosts):
        if ghost['letter'] == key_upper:
            # Hide and clear the ghost
            ghost['turtle'].hideturtle()
            ghost['letter_turtle'].clear()
            ghost['letter_turtle'].hideturtle()
            # Remove ghost from list
            ghosts = ghosts[:i] + ghosts[i+1:]
            score += 10
            update_score()
            screen.update()  # Force immediate screen update
            return
    
    # If no matching ghost found, deduct points
    score -= 5
    if score < 0:
        score = 0
    update_score()


def check_game_over():
    """Check if any ghost has reached the cat"""
    global game_over
    for ghost in ghosts:
        _, _, distance = ghost_distance(ghost)
        
        if distance <= 40:
            game_over = True
            return True
    return False


def display_game_over():
    """Display game over message and update leaderboard"""
    global score
    
    # Add score to leaderboard with player name
    add_to_leaderboard(score, player_name)
    
    game_over_pen.clear()
    game_over_pen.penup()
    game_over_pen.goto(0, 0)
    game_over_pen.pendown()
    game_over_pen.write("GAME OVER", align="center", font=("Arial", 48, "bold"))
    game_over_pen.penup()
    game_over_pen.goto(0, -50)
    game_over_pen.pendown()
    game_over_pen.write(f"Final Score: {score}", align="center", font=("Arial", 24, "normal"))
    
    # Display leaderboard
    display_leaderboard()


def get_current_ghost_speed():
    """Calculate current ghost speed based on elapsed time (10 second intervals)"""
    if game_start_time == 0:
        base_speed = GHOST_SPEED
    else:
        elapsed_time = time.time() - game_start_time
        speed_increases = int(elapsed_time / SPEED_INCREASE_INTERVAL)
        base_speed = GHOST_SPEED + (speed_increases * SPEED_INCREASE_AMOUNT)
    
    if score == 0:
        base_speed += 0.5
    
    return base_speed


def game_loop():
    """Main game loop - handles spawning and movement"""
    global last_spawn_time, game_over
    
    current_time = time.time()
    
    # Spawn new ghost every 2 seconds
    if not game_over and current_time - last_spawn_time >= GHOST_SPAWN_INTERVAL:
        letter = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        create_ghost(letter)
        last_spawn_time = current_time
    
    # Get current ghost speed (increases over time)
    current_speed = get_current_ghost_speed()
    
    # Move ghosts toward the cat
    for ghost in ghosts[:]:  
        dx, dy, distance = ghost_distance(ghost)
        
        if distance > 0:
            ghost['x'] += (dx / distance) * current_speed
            ghost['y'] += (dy / distance) * current_speed
        
        draw_ghost(ghost)
    
    # Update score
    update_score()
    
    # Redraw leaderboard to keep it visible
    if not game_over:
        display_leaderboard()
    
    # Check game over
    if not game_over and check_game_over():
        display_game_over()
    
    screen.update()
    
    # Ensure screen is still listening for events
    if not game_over:
        screen.ontimer(game_loop, 16)


# Get player name (before setting up listeners to avoid conflicts)
player_name = screen.textinput("Player Name", "Enter your name:")
if not player_name or player_name.strip() == "":
    player_name = "Player"  # Default if no name entered
else:
    player_name = player_name.strip()

# Force screen update after textinput
screen.update()

# Setup keyboard listeners for all letter keys (after textinput to ensure they work)
# Note: Canvas bindings below handle the key presses, so we don't need turtle bindings
# to avoid double-processing. If canvas bindings don't work, uncomment the turtle bindings below:
# for letter in "abcdefghijklmnopqrstuvwxyz":
#     screen.onkeypress(lambda l=letter: handle_key_press(l), letter)
# screen.listen()

# Ensure screen has focus for keyboard input
screen.update()  # Update to show window
time.sleep(0.2)  # Small delay to ensure window is ready

# Try to get canvas and bind directly
try:
    canvas = screen.getcanvas()
    if canvas:
        canvas.focus_set()
        try:
            canvas.focus_force()  # Force focus on macOS (may not exist on all platforms)
        except:
            pass
        
        # Make canvas focusable
        canvas.config(takefocus=True)
        
        # Bind directly to canvas - this is what makes keyboard input work
        def on_key_press(event):
            try:
                key = event.char.lower()
                if key and key.isalpha():
                    handle_key_press(key)
            except Exception:
                pass
        
        canvas.bind("<KeyPress>", on_key_press)
except Exception:
    pass


# Initialize spawn timer
last_spawn_time = time.time()
game_start_time = time.time()

# Display leaderboard at start
display_leaderboard()

# Initial screen update
screen.update()

# Start game loop
game_loop()

# Main event loop - this processes keyboard events
screen.mainloop()

