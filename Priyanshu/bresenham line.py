import pygame
import sys
import time

pygame.init()

width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Bresenham Line Drawing')

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

def bresenham_line(x1, y1, x2, y2, delay=0.01):
    screen.fill(WHITE)

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    x, y = x1, y1

    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    if dy <= dx:
        err = dx // 2
        while x != x2:
            pygame.draw.circle(screen, GREEN, (x, y), 2)
            pygame.display.update()
            time.sleep(delay)
            err -= dy
            if err < 0:
                y += sy
                err += dx
            x += sx
    else:
        err = dy // 2
        while y != y2:
            pygame.draw.circle(screen, GREEN, (x, y), 2)
            pygame.display.update()
            time.sleep(delay)
            err -= dx
            if err < 0:
                x += sx
                err += dy
            y += sy

    # Draw the final point
    pygame.draw.circle(screen, GREEN, (x2, y2), 2)
    pygame.display.update()

    # Keep window open until closed
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

# Example usage:
bresenham_line(50, 50, 550, 400, delay=0.005)
