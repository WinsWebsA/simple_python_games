import pygame as pg
from sys import exit

# --- Setup and Initialization ---
RES_W, RES_H = 600, 600
pg.init()
screen = pg.display.set_mode((RES_W, RES_H))
pg.display.set_caption("Simple Paddle & Ball")
clock = pg.time.Clock()
WHITE = (255, 255, 255)
RED = (255, 0, 0)
PADDLE_W, PADDLE_H = 80, 10
BALL_SIZE = 10

# --- NEW: Font Setup ---
# Initialize the default Pygame font for displaying text
font_big = pg.font.Font(None, 74)
font_small = pg.font.Font(None, 36)

# --- Game State Management ---
# Define a function to reset all game variables for a new round
def reset_game():
    global paddle, ball, ball_dx, ball_dy, hit_count, game_state
    
    # Game Objects Reset
    paddle = pg.Rect(RES_W // 2 - PADDLE_W // 2, RES_H - 40, PADDLE_W, PADDLE_H)
    
    # Ball starts near the top (y=10)
    ball = pg.Rect(RES_W // 2 - BALL_SIZE // 2, 10, BALL_SIZE, BALL_SIZE)
    
    # Movement/Score Reset
    # Reduced initial speed from 5 to 3
    ball_dx, ball_dy = 3, 3 # Initial speed and direction
    hit_count = 0        # Counter for paddle hits
    game_state = "RUNNING" # Set the state to running
    print("Game Started/Restarted!")

#  New Challenge Variables (kept the same) 
SPEED_INCREMENT = 0.1  # Amount to increase speed by
SPEED_THRESHOLD = 2  # Number of hits before speed increases (e.g., every 5 hits)

# ---  ---
# Initialize game_state or 
game_state = "START" # Use 'START' or 'MENU' before the first reset
reset_game() # Call once at the start to set up initial objects

# --- Main Game Loop ---
while True:
    for event in pg.event.get():
        if event.type == pg.QUIT: exit()

        # Check for a restart key press (e.g., Spacebar) ONLY if the game is over
        if game_state == "GAME_OVER":
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    reset_game()
    
    # --- Game Logic (Only runs when the state is RUNNING) ---
    if game_state == "RUNNING":
        # 1. Paddle Movement (Simplified: follows the mouse X position)
        paddle.x = pg.mouse.get_pos()[0] - PADDLE_W // 2 # Center the paddle on the mouse
        
        # Keep paddle within screen boundaries
        if paddle.left < 0: paddle.left = 0
        if paddle.right > RES_W: paddle.right = RES_W
        
        # 2. Ball Movement
        ball.x += ball_dx
        ball.y += ball_dy

        # 3. Ball Collision Logic
        # Top Wall Collision
        if ball.top <= 0:
            ball_dy *= -1
        
        # Left/Right Wall Collision
        if ball.left <= 0 or ball.right >= RES_W:
            ball_dx *= -1
            
        # Paddle Collision
        if ball.colliderect(paddle) and ball_dy > 0: # Check if the ball is moving downwards
            ball_dy *= -1
            
            # *** ACCELERATION LOGIC ADDED HERE ***
            hit_count += 1
            
            # Check if it's time to speed up the ball
            if hit_count % SPEED_THRESHOLD == 0:
                # Increase the magnitude of the velocity components
                
                # Increase X speed, maintaining its current direction
                if ball_dx > 0:
                    ball_dx += SPEED_INCREMENT
                else:
                    ball_dx -= SPEED_INCREMENT
                    
                # Increase Y speed, maintaining its current direction (should always be negative here)
                if ball_dy < 0:
                    ball_dy -= SPEED_INCREMENT
                    
                print(f"Speed increased! New speed: {abs(ball_dx)}")
                
        
        # Game Over (Ball hits the floor)
        if ball.bottom >= RES_H:
            print("Game Over! Final Score: ", hit_count) # Show score once
            game_state = "GAME_OVER" # Change state to stop logic from running

    # 4. Drawing
    screen.fill((0, 0, 0)) # Black background
    pg.draw.rect(screen, WHITE, paddle)
    pg.draw.ellipse(screen, RED, ball)

    # *** NEW: Display Game Over message ***
    if game_state == "GAME_OVER":
        # Draw "GAME OVER"
        text_go = font_big.render("GAME OVER", True, WHITE)
        text_go_rect = text_go.get_rect(center=(RES_W // 2, RES_H // 2 - 50))
        screen.blit(text_go, text_go_rect)
        
        # Draw "Press SPACE to restart"
        text_restart = font_small.render(f"Final Score: {hit_count} - Press SPACE to restart", True, WHITE)
        text_restart_rect = text_restart.get_rect(center=(RES_W // 2, RES_H // 2 + 20))
        screen.blit(text_restart, text_restart_rect)
    
    # Update screen
    pg.display.flip()
    clock.tick(60)