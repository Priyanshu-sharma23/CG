import pygame
import sys
import time

pygame.init()

width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Bresenham Circle Drawing')

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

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
        pygame.draw.circle(screen, BLUE, pt, 2)

def bresenham_circle(xc, yc, r, delay=0.01):
    x = 0
    y = r
    d = 3 - 2 * r

    screen.fill(WHITE)
    draw_circle_points(xc, yc, x, y)
    pygame.display.update()
    time.sleep(delay)

    while y >= x:
        x += 1

        if d > 0:
            y -= 1
            d = d + 4 * (x - y) + 10
        else:
            d = d + 4 * x + 6

        draw_circle_points(xc, yc, x, y)
        pygame.display.update()
        time.sleep(delay)

    # Keep window open until closed
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

# Run the Bresenham circle function
bresenham_circle(300, 300, 100, delay=0.01)
