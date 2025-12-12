import pygame as pg
import random
from sys import exit

# --- 1. Setup Constants and Initialization ---
RES = 800  # Window resolution (800x800 pixels)
SIZE = 50  # Tile size (50x50 pixels)
# Helper function to get a random position that aligns with the grid (tile size)
get_random_position = lambda: random.randrange(0, RES // SIZE) * SIZE

# Initialize Pygame
pg.init()
screen = pg.display.set_mode([RES, RES])
clock = pg.time.Clock()
pg.display.set_caption("Python Snake Game")

# --- 2. Game Variables ---
# Snake head (Rect object)
snake = pg.rect.Rect([0, 0, SIZE - 2, SIZE - 2])
snake.topleft = get_random_position(), get_random_position()

# Snake properties
length = 1
segments = [snake.copy()]
direction = (SIZE, 0) # (dx, dy) movement vector, initially stopped
time, time_step = 0, 500 # Speed control (100ms delay between steps)

# Dictionary to prevent movement in the direct opposite direction
ALLOW_MOVE = {pg.K_w: True, pg.K_s: True, pg.K_a: False, pg.K_d: True}

# Food object
food = snake.copy()
food.topleft = get_random_position(), get_random_position()

# --- 3. Main Game Loop ---
while True:
    # 3a. Event Handling (Closing the game and Key Presses)
    for event in pg.event.get():
        if event.type == pg.QUIT: exit()
        
        if event.type == pg.KEYDOWN:
            key = event.key
            
            # W (UP) - Check if moving down is allowed
            if key == pg.K_w and ALLOW_MOVE[pg.K_w]:
                direction = (0, -SIZE); ALLOW_MOVE = {pg.K_w: True, pg.K_s: False, pg.K_a: True, pg.K_d: True}
            # S (DOWN) - Check if moving up is allowed
            elif key == pg.K_s and ALLOW_MOVE[pg.K_s]:
                direction = (0, SIZE); ALLOW_MOVE = {pg.K_w: False, pg.K_s: True, pg.K_a: True, pg.K_d: True}
            # A (LEFT) - Check if moving right is allowed
            elif key == pg.K_a and ALLOW_MOVE[pg.K_a]:
                direction = (-SIZE, 0); ALLOW_MOVE = {pg.K_w: True, pg.K_s: True, pg.K_a: True, pg.K_d: False}
            # D (RIGHT) - Check if moving left is allowed
            elif key == pg.K_d and ALLOW_MOVE[pg.K_d]:
                direction = (SIZE, 0); ALLOW_MOVE = {pg.K_w: True, pg.K_s: True, pg.K_a: False, pg.K_d: True}

    # 3b. Time-based Movement Logic
    time_now = pg.time.get_ticks()
    if time_now - time > time_step:
        time = time_now
        snake.move_ip(direction) # Move the snake head by the direction vector

        # --- 3c. Collision Checks (Game Over) ---
        # 1. Self-Collision (checking if the head's position is in the rest of the body)
        self_eat = snake.topleft in [segment.topleft for segment in segments[:-1]]
        
        # 2. Boundary Collision (checking if the head is outside the window bounds)
        out_of_bounds = not (0 <= snake.left < RES and 0 <= snake.top < RES)
        
        if self_eat or out_of_bounds:
            # Restart Game logic
            snake.topleft = get_random_position(), get_random_position()
            food.topleft = get_random_position(), get_random_position()
            length = 1
            segments = [snake.copy()]
            direction = (0, 0)
            ALLOW_MOVE = {pg.K_w: True, pg.K_s: True, pg.K_a: True, pg.K_d: True}

        # --- 3d. Food Collision (Grow Snake) ---
        if snake.topleft == food.topleft:
            food.topleft = get_random_position(), get_random_position()
            length += 1
        
        # --- 3e. Update Snake Segments ---
        segments.append(snake.copy()) # Add the new head position
        segments = segments[-length:] # Keep only the required number of segments

    # --- 3f. Drawing ---
    screen.fill('black')
    
    # Draw food (Red)
    pg.draw.rect(screen, 'red', food) 
    
    # Draw snake (Green) - iterating through all segments
    [pg.draw.rect(screen, 'green', segment) for segment in segments]

    # Update Display and Cap FPS
    pg.display.flip()
    clock.tick(60)