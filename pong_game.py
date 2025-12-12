import pygame as pg
from sys import exit
import random

# --- Setup and Initialization ---
RES_W, RES_H = 800, 600
pg.init()
screen = pg.display.set_mode((RES_W, RES_H))
pg.display.set_caption("Pygame Pong")
clock = pg.time.Clock()
WHITE = (255, 255, 255)
PADDLE_W, PADDLE_H = 15, 100
BALL_SIZE = 15

# --- Game Objects ---
# Paddles (Rectangles)
paddle_a = pg.Rect(50, RES_H // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
paddle_b = pg.Rect(RES_W - 50 - PADDLE_W, RES_H // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
# Ball
ball = pg.Rect(RES_W // 2 - BALL_SIZE // 2, RES_H // 2 - BALL_SIZE // 2, BALL_SIZE, BALL_SIZE)

# Movement Variables
ball_dx = random.choice([-3, 3])
ball_dy = random.choice([-3, 3])
paddle_speed = 10

# --- Game Functions ---
def reset_ball():
    # Center the ball and reverse its horizontal direction
    ball.center = (RES_W // 2, RES_H // 2)
    global ball_dx, ball_dy
    ball_dx *= -1
    ball_dy = random.choice([-5, 5])

# --- Main Game Loop ---
while True:
    for event in pg.event.get():
        if event.type == pg.QUIT: exit()

    # 1. Paddle Movement (Keyboard Input)
    keys = pg.key.get_pressed()
    # Player A (Left Paddle)
    if keys[pg.K_w] and paddle_a.top > 0:
        paddle_a.y -= paddle_speed
    if keys[pg.K_s] and paddle_a.bottom < RES_H:
        paddle_a.y += paddle_speed
    # Player B (Right Paddle)
    if keys[pg.K_UP] and paddle_b.top > 0:
        paddle_b.y -= paddle_speed
    if keys[pg.K_DOWN] and paddle_b.bottom < RES_H:
        paddle_b.y += paddle_speed

    # 2. Ball Movement
    ball.x += ball_dx
    ball.y += ball_dy

    # 3. Ball Collision Logic
    # Top/Bottom Wall Collision
    if ball.top <= 0 or ball.bottom >= RES_H:
        ball_dy *= -1 # Reverse vertical direction
    
    # Paddle Collision
    if ball.colliderect(paddle_a) or ball.colliderect(paddle_b):
        ball_dx *= -1 # Reverse horizontal direction

    # Scoring (Left/Right Wall Collision)
    if ball.left <= 0 or ball.right >= RES_W:
        reset_ball() # Reset ball to center

    # 4. Drawing
    screen.fill((0, 0, 0)) # Black background
    pg.draw.rect(screen, WHITE, paddle_a)
    pg.draw.rect(screen, WHITE, paddle_b)
    pg.draw.ellipse(screen, WHITE, ball)
    pg.draw.aaline(screen, WHITE, (RES_W // 2, 0), (RES_W // 2, RES_H)) # Center line

    # Update screen
    pg.display.flip()
    clock.tick(60) # 60 FPS cap