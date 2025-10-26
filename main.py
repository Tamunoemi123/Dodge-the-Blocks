import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🏃‍♂️ Dodge the Blocks!")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 60, 60)
BLUE = (60, 120, 255)
GREEN = (60, 255, 100)
GRAY = (180, 180, 180)

# Fonts
font = pygame.font.SysFont("arial", 36)
small_font = pygame.font.SysFont("arial", 24)

# Clock and game variables
clock = pygame.time.Clock()
player_size = 50
enemy_size = 50
player_pos = [WIDTH // 2, HEIGHT - 2 * player_size]
enemy_list = []
speed = 6
score = 0
game_over = False

# Sounds (optional)
# pygame.mixer.init()
# crash_sound = pygame.mixer.Sound("crash.wav")

# Functions
def drop_enemies(enemy_list):
    delay = random.random()
    if len(enemy_list) < 8 and delay < 0.15:
        x_pos = random.randint(0, WIDTH - enemy_size)
        enemy_list.append([x_pos, 0])

def draw_enemies(enemy_list):
    for enemy_pos in enemy_list:
        pygame.draw.rect(screen, RED, (enemy_pos[0], enemy_pos[1], enemy_size, enemy_size))

def update_enemy_positions(enemy_list, score):
    for idx, enemy_pos in enumerate(enemy_list):
        if enemy_pos[1] >= 0 and enemy_pos[1] < HEIGHT:
            enemy_pos[1] += speed
        else:
            enemy_list.pop(idx)
            score += 1
    return score

def detect_collision(player_pos, enemy_pos):
    px, py = player_pos
    ex, ey = enemy_pos
    if (ex < px < ex + enemy_size or ex < px + player_size < ex + enemy_size) and \
       (ey < py < ey + enemy_size or ey < py + player_size < ey + enemy_size):
        return True
    return False

def check_collisions(enemy_list, player_pos):
    for enemy_pos in enemy_list:
        if detect_collision(player_pos, enemy_pos):
            return True
    return False

# Main game loop
while True:
    screen.fill(BLACK)

    if not game_over:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Movement controls
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_pos[0] > 0:
            player_pos[0] -= 10
        if keys[pygame.K_RIGHT] and player_pos[0] < WIDTH - player_size:
            player_pos[0] += 10

        # Enemy logic
        drop_enemies(enemy_list)
        score = update_enemy_positions(enemy_list, score)

        # Draw player and enemies
        pygame.draw.rect(screen, BLUE, (player_pos[0], player_pos[1], player_size, player_size))
        draw_enemies(enemy_list)

        # Collision detection
        if check_collisions(enemy_list, player_pos):
            game_over = True
            # crash_sound.play()  # if you add sound file

        # Display score
        score_text = font.render("Score: " + str(score), True, WHITE)
        screen.blit(score_text, (10, 10))

    else:
        # Game Over Screen
        over_text = font.render("💀 GAME OVER 💀", True, RED)
        score_text = small_font.render(f"Final Score: {score}", True, WHITE)
        restart_text = small_font.render("Press SPACE to Restart or ESC to Quit", True, GRAY)

        screen.blit(over_text, (180, 250))
        screen.blit(score_text, (240, 320))
        screen.blit(restart_text, (150, 370))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Reset the game
                    enemy_list.clear()
                    player_pos = [WIDTH // 2, HEIGHT - 2 * player_size]
                    score = 0
                    speed = 6
                    game_over = False
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

    # Difficulty scaling
    if score % 10 == 0 and score != 0:
        speed = min(20, speed + 0.02)  # Increase difficulty gradually

    pygame.display.update()
    clock.tick(30)
