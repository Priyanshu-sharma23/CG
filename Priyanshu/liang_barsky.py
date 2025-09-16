import matplotlib.pyplot as plt

def liang_barsky(x_min, y_min, x_max, y_max, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    p = [-dx, dx, -dy, dy]
    q = [x1 - x_min, x_max - x1, y1 - y_min, y_max - y1]

    t_enter = 0.0
    t_exit = 1.0

    for i in range(4):
        pi = p[i]
        qi = q[i]

        if pi == 0:
            if qi < 0:
                return None  # Line is parallel and outside
            # Line is parallel and inside or on the edge; continue
        else:
            t = qi / pi
            if pi < 0:
                t_enter = max(t_enter, t)
            else:
                t_exit = min(t_exit, t)

    if t_enter > t_exit:
        return None  # Line is outside the clipping window

    x1_clip = x1 + t_enter * dx
    y1_clip = y1 + t_enter * dy
    x2_clip = x1 + t_exit * dx
    y2_clip = y1 + t_exit * dy
    print(x1_clip)
    print(x2_clip)
    print(y1_clip)
    print(y2_clip)
    return (x1_clip, y1_clip, x2_clip, y2_clip)


def draw_line_clipping():
    # Define the clipping window
    x_min, y_min = 20, 20
    x_max, y_max = 90, 70

    # Define the line to be clipped
    x1, y1 = 10, 30
    x2, y2 = 80, 90

    # Apply Liang-Barsky algorithm
    result = liang_barsky(x_min, y_min, x_max, y_max, x1, y1, x2, y2)

    # Plot the clipping window
    plt.figure()
    plt.title("Liang-Barsky Line Clipping")
    plt.xlabel("X")
    plt.ylabel("Y")

    # Draw clipping rectangle
    rect_x = [x_min, x_max, x_max, x_min, x_min]
    rect_y = [y_min, y_min, y_max, y_max, y_min]
    plt.plot(rect_x, rect_y, 'k--', label="Clipping Window")

    # Draw original line
    plt.plot([x1, x2], [y1, y2], 'r-', label="Original Line")

    # Draw clipped line if it exists
    if result:
        x1c, y1c, x2c, y2c = result
        plt.plot([x1c, x2c], [y1c, y2c], 'g-', linewidth=2.5, label="Clipped Line")
    else:
        print("Line lies completely outside the clipping window.")

    plt.legend()
    plt.grid(True)
    plt.axis("equal")
    plt.xlim(0, 120)
    plt.ylim(0, 120)
    plt.show()


if __name__ == "__main__":
    draw_line_clipping()
