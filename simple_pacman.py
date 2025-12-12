import pygame
import random

pygame.init()

# --- Setup and Constants ---
WIDTH, HEIGHT = 600, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Pac-Man")
clock = pygame.time.Clock()

# Colors (R, G, B)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Maze definition (1 = wall, 0 = path/pellet, 2 = path/no pellet)
maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

TILE_SIZE = 30
ROWS = len(maze)
COLS = len(maze[0])

# Initial positions
player_x, player_y = 1, 1
player_dir = (0, 0)
next_dir = (0, 0)
# [[gx, gy], [gx, gy]]
ghosts = [[18, 1], [18, 9], [1, 9]] # Note: changed initial ghost y-positions slightly to be on path
# [[dx, dy], [dx, dy]]
ghost_dirs = [[0, 1], [0, -1], [1, 0]]

score = 0
font = pygame.font.Font(None, 36)
game_over = False
won = False

# --- Helper Function ---
def can_move(x, y):
    # Check boundaries and if the next tile is not a wall (1)
    if 0 <= x < COLS and 0 <= y < ROWS:
        return maze[y][x] != 1
    return False

# --- Game Loop ---
running = True
while running:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                next_dir = (1, 0)
            elif event.key == pygame.K_LEFT:
                next_dir = (-1, 0)
            elif event.key == pygame.K_UP:
                next_dir = (0, -1)
            elif event.key == pygame.K_DOWN:
                next_dir = (0, 1)
            # The code shows K_r (R key) used to exit the loop/quit the game
            elif event.key == pygame.K_r and (game_over or won):
                running = False

    # 2. Player Movement and Logic
    if not game_over and not won:
        # Check if new direction is possible, and update player_dir if it is
        if can_move(player_x + next_dir[0], player_y + next_dir[1]):
            player_dir = next_dir

        # Try to move in the current direction
        new_x = player_x + player_dir[0]
        new_y = player_y + player_dir[1]

        if can_move(new_x, new_y):
            player_x, player_y = new_x, new_y

            # Pellet Eating Logic: maze[y][x] == 0 means pellet is present
            if maze[player_y][player_x] == 0:
                maze[player_y][player_x] = 2 # Mark as eaten (2 means path, no pellet)
                score += 10

        # Check for Win condition
        pellets_left = sum(row.count(0) for row in maze)
        if pellets_left == 0:
            won = True

        # 3. Ghost Movement Logic
        for i in range(len(ghosts)):
            gx, gy = ghosts[i]
            dx, dy = ghost_dirs[i]

            # Calculate next position based on current direction
            next_gx, next_gy = gx + dx, gy + dy

            # Check if the ghost can move in its current direction
            if not can_move(next_gx, next_gy):
                # If blocked, find a new valid direction
                possible_dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
                random.shuffle(possible_dirs)

                # Find the first possible move
                for pdx, pdy in possible_dirs:
                    if can_move(gx + pdx, gy + pdy):
                        ghost_dirs[i] = (pdx, pdy)
                        break
            else:
                # 10% chance to randomly change direction even if not blocked
                if random.random() < 0.1:
                    possible_dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
                    # Get all valid directions from the current position
                    valid_dirs = []
                    for pdx, pdy in possible_dirs:
                        if can_move(gx + pdx, gy + pdy):
                            valid_dirs.append((pdx, pdy))
                    ghost_dirs[i] = random.choice(valid_dirs) # Pick a new direction

            # Move the ghost based on its new or old direction
            ghosts[i][0] += ghost_dirs[i][0]
            ghosts[i][1] += ghost_dirs[i][1]

            # Check for loss condition (collision)
            if player_x == ghosts[i][0] and player_y == ghosts[i][1]:
                game_over = True
                # The video code sets player_y = ghosts[1][1] if game_over,
                # which isn't necessary here but was present in one image:
                # player_y = ghosts[1][1] 

    # 4. Drawing / Rendering
    screen.fill(BLACK)

    # Draw the maze (Walls and Pellets)
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == 1: # Wall (Blue rectangle)
                pygame.draw.rect(screen, BLUE, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            elif cell == 0: # Pellet (Yellow circle)
                center_x = x * TILE_SIZE + TILE_SIZE // 2
                center_y = y * TILE_SIZE + TILE_SIZE // 2
                pygame.draw.circle(screen, YELLOW, (center_x, center_y), 4)

    # Draw Pac-Man (Player)
    player_center_x = player_x * TILE_SIZE + TILE_SIZE // 2
    player_center_y = player_y * TILE_SIZE + TILE_SIZE // 2
    pygame.draw.circle(screen, YELLOW, (player_center_x, player_center_y), 12)

    # Draw Ghosts
    for gx, gy in ghosts:
        ghost_center_x = gx * TILE_SIZE + TILE_SIZE // 2
        ghost_center_y = gy * TILE_SIZE + TILE_SIZE // 2
        pygame.draw.circle(screen, RED, (ghost_center_x, ghost_center_y), 12)

    # Draw Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, HEIGHT - 40))

    # Draw Game Status
    if game_over:
        msg = font.render("GAME OVER!", True, RED)
        screen.blit(msg, (WIDTH // 2 - 80, HEIGHT // 2))
    elif won:
        msg = font.render("YOU WIN!", True, YELLOW)
        screen.blit(msg, (WIDTH // 2 - 70, HEIGHT // 2))

    # 5. Update display and set framerate
    pygame.display.flip()
    # The image shows clock.tick(8), setting frame rate to 8 FPS
    clock.tick(8)

pygame.quit()