import pygame

pygame.init()
height = 400
width = 600
circle_x = width//2
circle_y = height//2
circle_radius = 40
speed = 4
white = (255,255,255)
red = (255,0,0)
display_surface = pygame.display.set_mode((width, height))
pygame.display.set_caption("My First Pygame Window")
clock =  pygame.time.Clock()
fps = 60
running = True

while running == True: 

    display_surface.fill(white)
    pygame.draw.circle(display_surface, red, ((circle_x),(circle_y)), circle_radius)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and circle_x > 0+circle_radius:
        circle_x = circle_x - speed
    if keys[pygame.K_w] and circle_y > circle_radius+0:
        circle_y = circle_y - speed
    if keys[pygame.K_s] and circle_y < height-circle_radius:
        circle_y = circle_y + speed
    if keys[pygame.K_d] and circle_x < width-circle_radius:
        circle_x = circle_x + speed
    pygame.display.update()
    clock.tick(fps)
pygame.quit()