import pygame
from os import path

pygame.init()

img_dir = path.join(path.dirname(__file__), "assets")

points = 0

white = (255, 255, 255)
height = 800
width = 1000
display_surface = pygame.display.set_mode((width, height))
pygame.display.set_caption("My First Pygame Window")

myfont = pygame.font.Font(None, 36)

gpu_width = (width//5.6)
gpu_height = (height//4.5)

soul = pygame.image.load(
    path.join(img_dir, "heart.png")
).convert_alpha()


soul = pygame.transform.scale(
    soul, (gpu_width, gpu_height)
)

soul_rect = soul.get_rect(topleft=((width//7), (height//2)-gpu_height//2))
running = True

while running == True : 

    display_surface.fill(white)
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if soul_rect.collidepoint(event.pos):
                points += 1
    
    points_text = myfont.render(
        f"Points : {points}", True, (0, 0, 0)
    )

    display_surface.blit(soul, soul_rect)
    display_surface.blit(points_text, (width-200, 10))       
    pygame.display.update()
pygame.quit()