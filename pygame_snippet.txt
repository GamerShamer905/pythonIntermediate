import pygame

pygame.init()

height = 400
width = 600
white = (255,255,255)
display_surface = pygame.display.set_mode((width, height))
pygame.display.set_caption("My First Pygame Window")

running = True

while running == True : 

    display_surface.fill(white)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
       
    pygame.display.update()
pygame.quit()