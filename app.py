import pygame
import random

# Initialize Pygame
pygame.init()

# --- Constants ---
WIDTH, HEIGHT = 600, 650
GRID_SIZE = 30
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = (HEIGHT - 50) // GRID_SIZE  # Leave space for score
PACMAN_COLOR = (255, 255, 0)
GHOST_COLORS = [(255, 0, 0), (255, 165, 0), (255, 0, 255), (0, 255, 255)]  # Red, Orange, Pink, Cyan
FOOD_COLOR = (255, 255, 255)
WALL_COLOR = (0, 0, 255)
BACKGROUND_COLOR = (0, 0, 0)
TEXT_COLOR = (255, 255, 255)
FONT_SIZE = 24
FONT_NAME = 'Arial'

# --- Game Setup ---
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pacman")
clock = pygame.time.Clock()
font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)

# --- Game Variables ---
player_x = GRID_WIDTH // 2
player_y = GRID_HEIGHT // 2
player_direction = 0  # 0: right, 1: left, 2: up, 3: down
player_speed = 3

ghosts = []
num_ghosts = 4  # Number of ghosts
for i in range(num_ghosts):
    ghost_x = random.randint(0, GRID_WIDTH - 1)
    ghost_y = random.randint(0, GRID_HEIGHT - 1)
    ghost_direction = random.randint(0, 3)
    ghosts.append({'x': ghost_x, 'y': ghost_y, 'direction': ghost_direction, 'color': GHOST_COLORS[i]})
ghost_speed = 2

food = []
for x in range(GRID_WIDTH):
    for y in range(GRID_HEIGHT):
        food.append({'x': x, 'y': y})

walls = []
# Define the walls of the maze (example - customize as you wish!)
wall_coordinates = [
    (0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (9, 0), (10, 0),
    (12, 0), (13, 0), (14, 0), (15, 0), (16, 0), (17, 0), (18, 0), (19, 0),
    (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9),
    (19, 1), (19, 2), (19, 3), (19, 4), (19, 5), (19, 6), (19, 7), (19, 8), (19, 9),
    (0, 11), (1, 11), (2, 11), (3, 11), (4, 11), (5, 11), (6, 11), (7, 11), (8, 11), (9, 11), (10, 11),
    (12, 11), (13, 11), (14, 11), (15, 11), (16, 11), (17, 11), (18, 11), (19, 11),
    (0, 19), (1, 19), (2, 19), (3, 19), (4, 19), (5, 19), (6, 19), (7, 19), (8, 19), (9, 19), (10, 19),
    (12, 19), (13, 19), (14, 19), (15, 19), (16, 19), (17, 19), (18, 19), (19, 19),
    (0, 10), (19, 10), (0, 12), (19, 12), (0, 13), (19, 13), (0, 14), (19, 14), (0, 15), (19, 15), (0, 16), (19, 16), (0, 17), (19, 17), (0, 18), (19, 18)
]
for x, y in wall_coordinates:
    walls.append({'x': x, 'y': y})

score = 0
game_over = False


# --- Helper Functions ---
def draw_grid():
    for x in range(GRID_WIDTH):
        for y in range(GRID_HEIGHT):
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, (50, 50, 50), rect, 1)  # Optional: draws a faint grid


def draw_player(x, y):
    center_x = x * GRID_SIZE + GRID_SIZE // 2
    center_y = y * GRID_SIZE + GRID_SIZE // 2
    pygame.draw.circle(screen, PACMAN_COLOR, (center_x, center_y), GRID_SIZE // 2)


def draw_ghost(x, y, color):
    rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
    pygame.draw.rect(screen, color, rect)


def draw_food():
    for f in food:
        center_x = f['x'] * GRID_SIZE + GRID_SIZE // 2
        center_y = f['y'] * GRID_SIZE + GRID_SIZE // 2
        pygame.draw.circle(screen, FOOD_COLOR, (center_x, center_y), GRID_SIZE // 4)


def draw_walls():
    for wall in walls:
        rect = pygame.Rect(wall['x'] * GRID_SIZE, wall['y'] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, WALL_COLOR, rect)


def move_player(direction):
    global player_x, player_y

    new_x, new_y = player_x, player_y

    if direction == 0:  # Right
        new_x += 1
    elif direction == 1:  # Left
        new_x -= 1
    elif direction == 2:  # Up
        new_y -= 1
    elif direction == 3:  # Down
        new_y += 1

    # Wall collision check
    if not is_wall(new_x, new_y):
        player_x, player_y = new_x, new_y

    # Wrap around the screen
    if player_x < 0:
        player_x = GRID_WIDTH - 1
    elif player_x >= GRID_WIDTH:
        player_x = 0
    if player_y < 0:
        player_y = GRID_HEIGHT - 1
    elif player_y >= GRID_HEIGHT:
        player_y = 0


def move_ghost(ghost):
    new_x, new_y = ghost['x'], ghost['y']
    if ghost['direction'] == 0:  # Right
        new_x += 1
    elif ghost['direction'] == 1:  # Left
        new_x -= 1
    elif ghost['direction'] == 2:  # Up
        new_y -= 1
    elif ghost['direction'] == 3:  # Down
        new_y += 1

    # Wall collision check for ghost
    if not is_wall(new_x, new_y):
        ghost['x'], ghost['y'] = new_x, new_y
    else:
        # Change direction if hitting a wall
        ghost['direction'] = random.randint(0, 3)

    # Wrap around the screen for ghosts
    if ghost['x'] < 0:
        ghost['x'] = GRID_WIDTH - 1
    elif ghost['x'] >= GRID_WIDTH:
        ghost['x'] = 0
    if ghost['y'] < 0:
        ghost['y'] = GRID_HEIGHT - 1
    elif ghost['y'] >= GRID_HEIGHT:
        ghost['y'] = 0


def eat_food():
    global score, food
    for i, f in enumerate(food):
        if f['x'] == player_x and f['y'] == player_y:
            score += 10
            del food[i]
            break


def is_wall(x, y):
    for wall in walls:
        if wall['x'] == x and wall['y'] == y:
            return True
    return False


def check_collision():
    global game_over
    for ghost in ghosts:
        if ghost['x'] == player_x and ghost['y'] == player_y:
            game_over = True
            break


def display_score():
    text_surface = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(text_surface, (10, HEIGHT - 40))


def display_game_over():
    text_surface = font.render("Game Over! Press SPACE to restart", True, TEXT_COLOR)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text_surface, text_rect)


def reset_game():
    global player_x, player_y, player_direction, score, food, game_over, ghosts

    player_x = GRID_WIDTH // 2
    player_y = GRID_HEIGHT // 2
    player_direction = 0
    score = 0
    food = []
    for x in range(GRID_WIDTH):
        for y in range(GRID_HEIGHT):
            food.append({'x': x, 'y': y})
    game_over = False

    # Reset ghosts
    ghosts = []
    for i in range(num_ghosts):
        ghost_x = random.randint(0, GRID_WIDTH - 1)
        ghost_y = random.randint(0, GRID_HEIGHT - 1)
        ghost_direction = random.randint(0, 3)
        ghosts.append({'x': ghost_x, 'y': ghost_y, 'direction': ghost_direction, 'color': GHOST_COLORS[i]})


# --- Main Game Loop ---
running = True
while running:
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                player_direction = 0
            elif event.key == pygame.K_LEFT:
                player_direction = 1
            elif event.key == pygame.K_UP:
                player_direction = 2
            elif event.key == pygame.K_DOWN:
                player_direction = 3
            if game_over and event.key == pygame.K_SPACE:
                reset_game()

    # --- Game Logic ---
    if not game_over:
        move_player(player_direction)
        for ghost in ghosts:
            move_ghost(ghost)
        eat_food()
        check_collision()

    # --- Drawing ---
    screen.fill(BACKGROUND_COLOR)
    # draw_grid()  # Optional:  for debugging
    draw_food()
    draw_walls()
    draw_player(player_x, player_y)
    for ghost in ghosts:
        draw_ghost(ghost['x'], ghost['y'], ghost['color'])
    display_score()

    if game_over:
        display_game_over()

    # --- Update Display ---
    pygame.display.flip()

    # --- FPS ---
    clock.tick(15)

# --- Quit Pygame ---
pygame.quit()