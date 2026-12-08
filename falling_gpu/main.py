
import pygame
import random
from os import path

pygame.init()

clock = pygame.time.Clock()
caught_gpu = 0
fps = 60
img_dir = path.join(path.dirname(__file__), "assets")

height = 400
width = 600

huang_x = width//2 - (width//4.5) + (width//(4.5*2))
huang_y = height - height//3
gpu_width = (width//7)//2
gpu_height = (height//4.5)//2
speed = 5
gpu_speed = 4

white = (255, 255, 255)

display_surface = pygame.display.set_mode((width, height))
pygame.display.set_caption("My First Pygame Window")
myfont = pygame.font.Font(None, 36)
running = True
graphics_card = pygame.image.load(path.join(img_dir, "graphics_card.png")).convert_alpha()
graphics_card = pygame.transform.scale( graphics_card, (gpu_width, gpu_height))
huang = pygame.image.load(path.join(img_dir, "jensen_huang.webp")).convert_alpha()
huang = pygame.transform.scale(huang, (width//4.5, height//3))
dial_up = pygame.mixer.Sound(path.join(img_dir, "dial_up.mp3"))
huang_rect = huang.get_rect(topleft=(huang_x, huang_y))
basket_rect = pygame.Rect(huang_x + 60,huang_y + 120,119,84)
gpu_rect = pygame.Rect(random.randint(0, width-50), -150,gpu_width,gpu_height)

while running:
    display_surface.fill(white)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_a] and huang_rect.left >= 0:
        huang_rect.x -= speed

    if keys[pygame.K_d] and huang_rect.right <= width:
        huang_rect.x += speed

 
    basket_rect.x = huang_rect.x + 60
    basket_rect.y = huang_rect.y + 120

  
    gpu_rect.y += gpu_speed


    if gpu_rect.colliderect(basket_rect):
        caught_gpu += 1
        dial_up.play()
        gpu_rect.x = random.randint(0, width- gpu_width)
        gpu_rect.y = -150

    
    if gpu_rect.top > height:
        gpu_rect.x = random.randint(0, width-gpu_width)
        gpu_rect.y = -150

    score_text = myfont.render( f"Score : {caught_gpu}", True, (0, 0, 255))

   
    display_surface.blit(huang, huang_rect)
    display_surface.blit(graphics_card, gpu_rect)
    display_surface.blit(score_text, (width-200, 10))


    pygame.draw.rect(display_surface, (255, 0, 0), basket_rect, 2)
    pygame.display.update()
    clock.tick(fps)

pygame.quit()
