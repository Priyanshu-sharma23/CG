import math
import matplotlib.pyplot as plt

# Circle parameters
xc, yc = 0, 0
r = 10

# Number of steps to approximate the circle
steps = int(2 * math.pi * r)

x_points = []
y_points = []

theta = 0
theta_increment = (2 * math.pi) / steps

for _ in range(steps + 1):
    x = xc + r * math.cos(theta)
    y = yc + r * math.sin(theta)
    x_points.append(x)
    y_points.append(y)
    theta += theta_increment

plt.figure(figsize=(6,6))
plt.plot(x_points, y_points, marker='o')
plt.title("Circle drawn using DDA-like algorithm")
plt.axis('equal')
plt.grid(True)
plt.show()
