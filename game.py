# -------------------------------
# Mana spēles versija (0.01)
# -------------------------------
# 
# -------------------------------

import pygame
import random

pygame.init()
# -------------------------------
width = 600
height = 400
fps = 30

clock = pygame.time.Clock()
surface = pygame.display.set_mode((width, height))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
    surface.fill((255, 255, 255))
	
    pygame.display.update()
    clock.tick(fps)
  class Player:
    def __init__(self):
        self.rect = pygame.Rect(0, 0, 60, 60)
        self.vel_y = 0
          def draw(self, surface):
        pygame.draw.rect(surface, (0, 0, 255), self.rect)
      p = Player()

    surface.fill((255, 255, 255))
	
    p.draw(surface)
	
    pygame.display.update()
    clock.tick(fps)

gravity = 2
floor_level = 350

def update(self):
    self.vel_y += gravity
    self.rect.y += self.vel_y

    if self.rect.bottom > floor_level:
        self.rect.bottom = floor_level
        self.vel_y = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    p.update()

    surface.fill((255, 255, 255))

    p.draw(surface)

    pygame.display.update()
    clock.tick(fps)

def on_ground(self):
    return self.rect.bottom == floor_level

jump_strength = 30

if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_SPACE:
        if p.on_ground():
            p.vel_y = -jump_strength

      self.rect.center = 100, -20
