import pygame
import math

# Initialize Pygame
pygame.init()

# Set up display
width, height = 400, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("DDA Circle in Pygame")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

def dda_circle(surface, cx, cy, r, steps=360, color=WHITE):
    angle_step = 2 * math.pi / steps
    theta = 0.0

    for _ in range(steps):
        x = int(cx + r * math.cos(theta))
        y = int(cy + r * math.sin(theta))
        surface.set_at((x, y), color)
        theta += angle_step

def main():
    running = True
    clock = pygame.time.Clock()

    cx, cy = width // 2, height // 2
    radius = 100

    while running:
        screen.fill(BLACK)

        dda_circle(screen, cx, cy, radius)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
