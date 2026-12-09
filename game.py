# --------------------
# Mana spēles versija: "Slimy day"
# Taustiņi ar ko vadīt: wasd // → ← ↑ ↓
# --------------------

import pygame
import random

# --------------------------SETTINGS 1--------------------------------- #
pygame.init()
width = 600
height = 400
fps = 30
slime_color = (108, 194, 43)
slime_pieces_color = (151, 219, 99)
text_color = (255, 255, 255)
speed = 3
# --------------------------SETTINGS 2--------------------------------- #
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
# --------------------------TEKSTS UZ DISPLAY--------------------------------- #
pygame.display.set_caption("Slimy day V0.1")
fonts = pygame.font.SysFont("Lexend", 28, bold=True)


pygame.quit()