import pygame
import sys
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

#background
background = pygame.image.load("assets/bekgron.jpeg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))
#player
player = pygame.image.load("assets/char.png")
player = pygame.transform.scale(player, (100, 100))
#enemy
enemy = pygame.image.load("assets/ghost.png")
enemy = pygame.transform.scale(enemy, (60, 60))


BLACK = (0, 0, 0)
x = (WIDTH // 2) - 40
y = HEIGHT - 120
speed = 6

enemy_x = 350
enemy_y = 50

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    if x < 0: x = 0
    if x > WIDTH - 80: x = WIDTH - 80
    if y < 0: y = 0
    if y > HEIGHT - 80: y = HEIGHT - 80


    screen.fill(BLACK)
    screen.blit(background, (0,0))
    
    screen.blit(player, (x, y))
    screen.blit(enemy, (enemy_x, enemy_y))

    # Perbarui tampilan
    pygame.display.update()
    clock.tick(60)