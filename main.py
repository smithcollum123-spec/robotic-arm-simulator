# Robotic Arm Simulator
import pygame
import math
# Initialize pygame
pygame.init()
#Create window
WIDTH = 1000
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Robotic Arm Simulator")
# Colors
BLACK = (0,0,0)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
# Main program loop
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      runnning = False
      screen.fill(BLACK)
      pygame.display.flip()
      pygame.quit()
