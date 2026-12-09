# --------------------
# Mana spēles versija: "Slimy day"
# Taustiņi ar ko vadīt: wasd // → ← ↑ ↓
# --------------------

import pygame
import random

pygame.init()
width = 600
height = 400
fps = 30

bgimage = pygame.image.load("background.jpg")
bgimage = pygame.transform.scale(bgimage, (600, 400))

clock = pygame.time.Clock()
surface = pygame.display.set_mode((width, height))

image = pygame.image.load("background.jpg")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    surface.fill((255, 255, 255))

    surface.blit(bgimage, (0, 0))

    pygame.display.update()
    clock.tick(fps)

pygame.quit()