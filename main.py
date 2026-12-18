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
# Robotic arm starting position
BASE_X = 400
BASE_Y = 550

# Arm segment lengths
ARM_1 = 150
ARM_2 = 120
ARM_3 = 90

# Joint angles
angle_1 = 60
angle_2 = -30
angle_3 = -20
# Main program loop
running = True
selected_joint = 0
while running:
  
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                selected_joint = 0

            elif event.key == pygame.K_2:
                selected_joint = 1

            elif event.key == pygame.K_3:
                selected_joint = 2

            elif event.key == pygame.K_RIGHT:

                if selected_joint == 0:
                    angle_1 += 5
                elif selected_joint == 1:
                    angle_2 += 5
                elif selected_joint == 2:
                    angle_3 += 5

            elif event.key == pygame.K_LEFT:

                if selected_joint == 0:
                    angle_1 -= 5
                elif selected_joint == 1:
                    angle_2 -= 5
                elif selected_joint == 2:
                    angle_3 -= 5

  screen.fill(BLACK)
  # Calculate first joint
  x1 = BASE_X + ARM_1 * math.cos(math.radians(angle_1))
  y1 = BASE_Y - ARM_1 * math.sin(math.radians(angle_1))

  # Calculate second joint
  total_angle_2 = angle_1 + angle_2

  x2 = x1 + ARM_2 * math.cos(math.radians(total_angle_2))
  y2 = y1 - ARM_2 * math.sin(math.radians(total_angle_2))

  # Calculate third joint
  total_angle_3 = angle_1 + angle_2 + angle_3

  x3 = x2 + ARM_3 * math.cos(math.radians(total_angle_3))
  y3 = y2 - ARM_3 * math.sin(math.radians(total_angle_3))

  # Draw robotic arm
  pygame.draw.line(screen, (50, 150, 255), (BASE_X, BASE_Y), (x1, y1), 12)

  pygame.draw.line(screen, (255, 160, 50), (x1, y1), (x2, y2), 12)

  pygame.draw.line(screen, (50, 220, 150), (x2, y2), (x3, y3), 12)

  # Draw joints
  for x, y in [(BASE_X, BASE_Y), (x1, y1), (x2, y2), (x3, y3)]:
              pygame.draw.circle(screen, WHITE, (int(x), int(y)), 10)
  pygame.display.flip()

pygame.quit()
