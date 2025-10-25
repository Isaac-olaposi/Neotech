import pygame
import random
import sys
from pygame import mixer

# Initialize pygame
pygame.init()
mixer.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Player
player_img = pygame.Surface((50, 40))
player_img.fill(GREEN)
player_x = WIDTH // 2 - 25
player_y = HEIGHT - 100
player_speed = 5

# Enemy
enemy_img = pygame.Surface((40, 40))
enemy_img.fill(WHITE)
enemies = []
enemy_speed = 5
enemy_spawn_rate = 30

# Bullet
bullet_img = pygame.Surface((5, 15))
bullet_img.fill(WHITE)
bullets = []
bullet_speed = 20
bullet_cooldown = 2

# Score
score = 0
font = pygame.font.SysFont('Arial', 32)

# Sounds
try:
    shoot_sound = mixer.Sound('punch.opus')
    explosion_sound = mixer.Sound('punch.opus')
    mixer.music.load('renpyallstars.ogg')
    mixer.music.play(-1)
except:
    print("Sound files not found. Continuing without sound.")

# Game loop
clock = pygame.time.Clock()
running = True

def spawn_enemy():
    x = random.randint(0, WIDTH - 40)
    y = random.randint(-100, -40)
    enemies.append([x, y])

def draw_player(x, y):
    screen.blit(player_img, (x, y))

def draw_enemy(x, y):
    screen.blit(enemy_img, (x, y))

def draw_bullet(x, y):
    screen.blit(bullet_img, (x, y))

def show_score():
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

def game_over():
    game_over_text = font.render("GAME OVER! Press R to restart", True, WHITE)
    screen.blit(game_over_text, (WIDTH//2 - 200, HEIGHT//2 - 16))
    pygame.display.update()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
        clock.tick(60)
    return False

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and bullet_cooldown == 0:
                bullets.append([player_x + 22, player_y])
                bullet_cooldown = 15
                try:
                    shoot_sound.play()
                except:
                    pass

    # Get key states for continuous movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_d] and player_x < WIDTH - 50:
        player_x += player_speed
    if keys[pygame.K_w] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_s] and player_y < HEIGHT - 40:
        player_y += player_speed

    # Spawn enemies
    if random.randint(1, enemy_spawn_rate) == 1:
        spawn_enemy()

    # Update bullets
    for bullet in bullets[:]:
        bullet[1] -= bullet_speed
        if bullet[1] < 0:
            bullets.remove(bullet)

    # Update enemies and check collisions
    for enemy in enemies[:]:
        enemy[1] += enemy_speed
        
        # Check if enemy reached bottom
        if enemy[1] > HEIGHT:
            enemies.remove(enemy)
            score -= 10  # Penalty for missing an enemy
            continue
            
        # Check collision with player
        if (player_x < enemy[0] + 40 and player_x + 50 > enemy[0] and
            player_y < enemy[1] + 40 and player_y + 40 > enemy[1]):
            try:
                explosion_sound.play()
            except:
                pass
            if game_over():
                # Reset game
                player_x = WIDTH // 2 - 25
                player_y = HEIGHT - 100
                enemies.clear()
                bullets.clear()
                score = 0
                enemy_speed = 2
                enemy_spawn_rate = 100
            else:
                running = False
            break
            
        # Check bullet collisions
        for bullet in bullets[:]:
            if (bullet[0] < enemy[0] + 40 and bullet[0] + 5 > enemy[0] and
                bullet[1] < enemy[1] + 40 and bullet[1] + 15 > enemy[1]):
                try:
                    explosion_sound.play()
                except:
                    pass
                enemies.remove(enemy)
                bullets.remove(bullet)
                score += 100
                
                # Increase difficulty
                if score % 500 == 0:
                    enemy_speed += 0.5
                    if enemy_spawn_rate > 10:
                        enemy_spawn_rate -= 2
                break

    # Update bullet cooldown
    if bullet_cooldown > 0:
        bullet_cooldown -= 1

    # Draw everything
    screen.fill(BLUE)
    
    for bullet in bullets:
        draw_bullet(bullet[0], bullet[1])
    
    for enemy in enemies:
        draw_enemy(enemy[0], enemy[1])
    
    draw_player(player_x, player_y)
    show_score()
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()