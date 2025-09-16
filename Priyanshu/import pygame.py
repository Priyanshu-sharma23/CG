import pygame
import sys
def DDA(x0,y0,x1,y1):
    dx=x1-x0
    dy=y1-y0
    steps=max(abs(dx),abs(dy))
    x_inc=dx/steps
    y_inc=dy/steps
    x,y=x0,y0
    pts=[] 
    for i in range(int(steps)+1):
        pts.append((round(x),round(y)))
        x+=x_inc
        y+=y_inc
    return pts
#initialize pygame

pygame.init()
width,height=600,600
screen =pygame.display.set_mode((width,height))
pygame.display.set_caption("DDA Line Drawing Algorithm")
clock=pygame.time.Clock()

#choose Line endpoints
x0,y0,x1,y1=30,40,350,260
points=DDA(x0,y0,x1,y1)

#Fill background
screen.fill((0,0,0))

#Main loop-animate plotting each pixel of the line
for pt in points:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.set_at(pt,(255,0,0))
    pygame.display.flip()
    pygame.time.delay(10)
    
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    clock.tick(30)