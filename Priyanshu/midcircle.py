import pygame
import sys
import time

pygame.init()

width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Midpoint Circle Drawing')

WHITE = (255, 255, 255)
RED = (255, 0, 0)

def draw_circle_points(xc, yc, x, y):
    points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x),
    ]
    for pt in points:
        pygame.draw.circle(screen, RED, pt, 2)

def midpoint_circle(xc, yc, r, delay=0.01):
    x = 0
    y = r
    p = 1 - r

    screen.fill(WHITE)
    draw_circle_points(xc, yc, x, y)
    pygame.display.update()
    time.sleep(delay)

    while x < y:
        x += 1
        if p < 0:
            p = p + 2 * x + 1
        else:
            y -= 1
            p = p + 2 * (x - y) + 1

        draw_circle_points(xc, yc, x, y)
        pygame.display.update()
        time.sleep(delay)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

# Run the midpoint circle function
midpoint_circle(300, 300, 100, delay=0.01)
