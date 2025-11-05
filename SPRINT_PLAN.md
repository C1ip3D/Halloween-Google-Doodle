# Magic Cat Academy - Sprint Plan

## Overview

Recreation of the Halloween 2016 Google Doodle (Magic Cat Academy) using Python's turtle library. Players type letters to help Momo the cat defeat ghosts.

---

## Sprint 1: Foundation & Static Graphics

**Goal:** Set up the game window and draw the main character (Momo the cat)

### User Stories:

1. **As a developer**, I want to set up a game window with proper dimensions and background, so the game has a playable area.
2. **As a player**, I want to see Momo the cat at the bottom of the screen, so I know who I'm playing as.

### Tasks:

- [ ] Set up turtle screen with window dimensions (800x600)
- [ ] Configure black background color
- [ ] Set up screen tracer for smooth animation
- [ ] Create cat turtle object
- [ ] Implement `draw_cat()` function:
  - Draw black circular head
  - Draw two triangular ears
  - Draw two white eyes with black pupils
  - Draw pink nose
  - Draw whiskers on both sides
- [ ] Position cat at bottom center (Y = -250)
- [ ] Test cat rendering on screen

### Deliverables:

- Game window opens successfully
- Momo the cat is visible at bottom center
- Cat has all features: head, ears, eyes, nose, whiskers

### Acceptance Criteria:

- Window displays with black background
- Cat is drawn correctly and positioned at bottom
- No errors when running the program

---

## Sprint 2: Ghost System & Movement

**Goal:** Create and animate ghost enemies that move toward the cat

### User Stories:

1. **As a developer**, I want to create ghost objects with random letters, so each ghost has a unique identifier.
2. **As a player**, I want to see ghosts appear from the top and move down, so I have enemies to fight.

### Tasks:

- [ ] Create ghost data structure (dictionary with turtle, letter, x, y)
- [ ] Implement `create_ghost(letter)` function:
  - Create new turtle for ghost
  - Assign random X position (-350 to 350)
  - Set Y position to spawn point (280)
  - Assign random letter (A-Z)
  - Add to ghosts list
- [ ] Implement `draw_ghost(ghost)` function:
  - Draw white circular head
  - Draw white body with wavy bottom
  - Draw two black eyes
  - Display letter above ghost in yellow
- [ ] Set up ghost spawning system:
  - Track spawn timer
  - Spawn new ghost every 2 seconds
  - Assign random letter to each ghost
- [ ] Implement ghost movement:
  - Update ghost Y position each frame
  - Move ghosts down at constant speed (2 pixels per frame)
  - Redraw ghosts at new positions

### Deliverables:

- Ghosts spawn from top of screen
- Ghosts move downward toward cat
- Each ghost displays a random letter
- Multiple ghosts can exist simultaneously

### Acceptance Criteria:

- Ghosts appear every 2 seconds
- Ghosts move smoothly downward
- Letters are visible above each ghost
- Ghosts maintain their shape and features while moving

---

## Sprint 3: Gameplay Mechanics - Letter Input & Combat

**Goal:** Implement player input system and ghost defeat mechanics

### User Stories:

1. **As a player**, I want to type letters to defeat ghosts, so I can play the game interactively.
2. **As a player**, I want my score to increase when I defeat ghosts, so I can track my progress.
3. **As a player**, I want the closest ghost with the matching letter to be defeated, so my input is meaningful.

### Tasks:

- [ ] Set up keyboard event listeners:
  - Register all 26 letter keys (a-z)
  - Use lambda functions to capture letter values correctly
  - Enable screen listening
- [ ] Implement `handle_key_press(key)` function:
  - Convert input to uppercase
  - Find first ghost with matching letter
  - Remove ghost from list
  - Clear ghost's turtle
  - Increment score by 10 points
- [ ] Implement `update_score()` function:
  - Clear previous score display
  - Display current score in top-left corner
  - Update score after each ghost defeat
- [ ] Test letter matching system:
  - Verify correct ghost is removed
  - Verify only one ghost is removed per key press
  - Verify score increases correctly

### Deliverables:

- All letter keys are functional
- Typing a letter defeats the matching ghost
- Score increases when ghosts are defeated
- Score displays correctly on screen

### Acceptance Criteria:

- Pressing any letter key (a-z) works
- Matching ghost disappears immediately
- Score increases by 10 for each defeated ghost
- Score display updates in real-time
- No errors when typing letters

---

## Sprint 4: Game Flow & Polish

**Goal:** Complete game loop, game over conditions, and final UI elements

### User Stories:

1. **As a player**, I want the game to end when a ghost reaches the cat, so there are consequences for not defending.
2. **As a player**, I want to see a game over screen with my final score, so I know how well I performed.
3. **As a developer**, I want a complete game loop that runs smoothly, so the game is playable from start to finish.

### Tasks:

- [ ] Implement `check_game_over()` function:
  - Check if any ghost's Y position reaches cat's position
  - Set game_over flag to True
  - Return True if game over condition met
- [ ] Implement `display_game_over()` function:
  - Clear game over display area
  - Display "GAME OVER" in large red text (center)
  - Display final score below game over message
- [ ] Complete `game_loop()` function:
  - Spawn ghosts at intervals
  - Update all ghost positions
  - Redraw all game elements (cat, ghosts)
  - Update score display
  - Check game over condition
  - Update screen
  - Schedule next frame (60 FPS)
  - Stop loop when game over
- [ ] Initialize game state:
  - Draw initial cat
  - Display initial score (0)
  - Set spawn timer
  - Start game loop
- [ ] Test complete game flow:
  - Game starts correctly
  - Ghosts spawn and move
  - Typing letters defeats ghosts
  - Game ends when ghost reaches cat
  - Game over screen displays correctly

### Deliverables:

- Complete playable game
- Game over condition works correctly
- Game over screen displays properly
- Smooth 60 FPS animation
- Game can be played from start to finish

### Acceptance Criteria:

- Game runs without errors
- Ghosts spawn continuously
- Game ends when ghost reaches cat (Y <= -170)
- Game over screen shows "GAME OVER" and final score
- All features work together seamlessly
- Game loop runs at approximately 60 FPS

---

## Sprint Timeline Summary

| Sprint   | Focus                        | Duration Estimate |
| -------- | ---------------------------- | ----------------- |
| Sprint 1 | Foundation & Static Graphics | 2-3 days          |
| Sprint 2 | Ghost System & Movement      | 2-3 days          |
| Sprint 3 | Gameplay Mechanics           | 2-3 days          |
| Sprint 4 | Game Flow & Polish           | 2-3 days          |

**Total Estimated Time:** 8-12 days

---

## Technical Notes

### Constants:

- Window: 800x600 pixels
- Cat position: Y = -250
- Ghost spawn: Y = 280
- Ghost speed: 2 pixels per frame
- Spawn interval: 2.0 seconds
- Score per ghost: 10 points

### Dependencies:

- Python 3.x
- turtle library (built-in)
- random library (built-in)
- time library (built-in)

### Code Organization:

- All code in single file: `magic_cat_academy.py`
- Global variables for game state
- Functions for each major feature
- Main execution at bottom of file
