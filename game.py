import pygame
import random
import sys

# Init
pygame.init()
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLUE = (30, 144, 255)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

# Skier
skier = pygame.Rect(WIDTH//2 - 15, HEIGHT - 80, 30, 30)

# Gates
gates = []
for i in range(5):
    x = random.randint(100, WIDTH-100)
    y = -i*200
    gates.append(pygame.Rect(x, y, 100, 10))

speed = 5
score = 0

def draw():
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, skier)  # skier = blue square
    for g in gates:
        pygame.draw.rect(screen, RED, g)
    # Score
    font = pygame.font.SysFont(None, 40)
    txt = font.render(f"Score: {score}", True, BLACK)
    screen.blit(txt, (10, 10))
    pygame.display.flip()

while True:
    # --- events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    # Replace these with mediapipe values later
    if keys[pygame.K_LEFT]:
        skier.x -= 7
    if keys[pygame.K_RIGHT]:
        skier.x += 7

    # --- game logic
    skier.x = max(0, min(WIDTH - skier.width, skier.x))

    for g in gates:
        g.y += speed
        if g.colliderect(skier):
            score += 1
            g.y = -200
            g.x = random.randint(100, WIDTH-100)

        if g.y > HEIGHT:
            g.y = -200
            g.x = random.randint(100, WIDTH-100)

    # --- draw
    draw()
    clock.tick(60)
