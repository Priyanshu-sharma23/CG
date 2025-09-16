import pygame
import sys

# Cohen-Sutherland constants
INSIDE = 0  # 0000
LEFT = 1    # 0001
RIGHT = 2   # 0010
BOTTOM = 4  # 0100
TOP = 8     # 1000

def compute_out_code(x, y, x_min, y_min, x_max, y_max):
    code = INSIDE
    if x < x_min:
        code |= LEFT
    elif x > x_max:
        code |= RIGHT
    if y < y_min:
        code |= BOTTOM
    elif y > y_max:
        code |= TOP
    return code

def cohen_sutherland_clip(x1, y1, x2, y2, x_min, y_min, x_max, y_max):
    out_code1 = compute_out_code(x1, y1, x_min, y_min, x_max, y_max)
    out_code2 = compute_out_code(x2, y2, x_min, y_min, x_max, y_max)
    accept = False

    while True:
        if not (out_code1 | out_code2):
            # Both points inside
            accept = True
            break
        elif out_code1 & out_code2:
            # Both points share an outside zone
            break
        else:
            # Some segment lies outside; clip it
            out_code_out = out_code1 if out_code1 != 0 else out_code2

            if out_code_out & TOP:
                x = x1 + (x2 - x1) * (y_max - y1) / (y2 - y1)
                y = y_max
            elif out_code_out & BOTTOM:
                x = x1 + (x2 - x1) * (y_min - y1) / (y2 - y1)
                y = y_min
            elif out_code_out & RIGHT:
                y = y1 + (y2 - y1) * (x_max - x1) / (x2 - x1)
                x = x_max
            elif out_code_out & LEFT:
                y = y1 + (y2 - y1) * (x_min - x1) / (x2 - x1)
                x = x_min

            if out_code_out == out_code1:
                x1, y1 = x, y
                out_code1 = compute_out_code(x1, y1, x_min, y_min, x_max, y_max)
            else:
                x2, y2 = x, y
                out_code2 = compute_out_code(x2, y2, x_min, y_min, x_max, y_max)

    if accept:
        return (int(x1), int(y1), int(x2), int(y2))
    else:
        return None

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Cohen-Sutherland Line Clipping")

clock = pygame.time.Clock()

# Define clipping rectangle coordinates
clip_rect = pygame.Rect(100, 100, 300, 200)
x_min, y_min = clip_rect.left, clip_rect.top
x_max, y_max = clip_rect.right, clip_rect.bottom

# Define line endpoints (you can change these)
line_start = (50, 50)
line_end = (450, 350)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((30, 30, 30))

    # Draw clipping rectangle (white)
    pygame.draw.rect(screen, (255, 255, 255), clip_rect, 2)

    # Draw original line (red)
    pygame.draw.line(screen, (255, 0, 0), line_start, line_end, 2)

    # Compute and draw clipped line (green)
    clipped = cohen_sutherland_clip(*line_start, *line_end, x_min, y_min, x_max, y_max)
    if clipped:
        pygame.draw.line(screen, (0, 255, 0), clipped[:2], clipped[2:], 3)

    pygame.display.flip()
    clock.tick(60)
