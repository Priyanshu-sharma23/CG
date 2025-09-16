import pygame
import sys

def midpoint_ellipse(screen, xc, yc, rx, ry, color):
    x = 0
    y = ry

    # Decision parameters for region 1
    ry_sq = ry * ry
    rx_sq = rx * rx
    two_ry_sq = 2 * ry_sq
    two_rx_sq = 2 * rx_sq

    # Initial decision parameter for region 1
    d1 = ry_sq - (rx_sq * ry) + (0.25 * rx_sq)
    dx = two_ry_sq * x
    dy = two_rx_sq * y

    # Region 1
    while dx < dy:
        # Plot the points in all four quadrants
        screen.set_at((xc + x, yc + y), color)
        screen.set_at((xc - x, yc + y), color)
        screen.set_at((xc + x, yc - y), color)
        screen.set_at((xc - x, yc - y), color)

        if d1 < 0:
            x += 1
            dx += two_ry_sq
            d1 += dx + ry_sq
        else:
            x += 1
            y -= 1
            dx += two_ry_sq
            dy -= two_rx_sq
            d1 += dx - dy + ry_sq

    # Decision parameter for region 2
    d2 = (ry_sq) * ((x + 0.5) ** 2) + (rx_sq) * ((y - 1) ** 2) - (rx_sq * ry_sq)

    # Region 2
    while y >= 0:
        # Plot the points in all four quadrants
        screen.set_at((xc + x, yc + y), color)
        screen.set_at((xc - x, yc + y), color)
        screen.set_at((xc + x, yc - y), color)
        screen.set_at((xc - x, yc - y), color)

        if d2 > 0:
            y -= 1
            dy -= two_rx_sq
            d2 += rx_sq - dy
        else:
            y -= 1
            x += 1
            dx += two_ry_sq
            dy -= two_rx_sq
            d2 += dx - dy + rx_sq

def main():
    pygame.init()
    width, height = 600, 400
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Midpoint Ellipse Algorithm")

    white = (255, 255, 255)
    black = (0, 0, 0)
    screen.fill(white)

    # Ellipse center and radii
    xc, yc = width // 2, height // 2
    rx, ry = 150, 100

    midpoint_ellipse(screen, xc, yc, rx, ry, black)

    pygame.display.flip()

    # Main loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

if __name__ == "__main__":
    main()
