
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

with open("high_score.txt", "r") as file:
    high_score = file.read()
    high_score = int(high_score)

myfont = pygame.font.Font(None, 36)

running = True

graphics_card = pygame.image.load(
    path.join(img_dir, "graphics_card.png")
).convert_alpha()

graphics_card = pygame.transform.scale(
    graphics_card, (gpu_width, gpu_height)
)

huang = pygame.image.load(
    path.join(img_dir, "jensen_huang.webp")
).convert_alpha()

huang = pygame.transform.scale(
    huang, (width//4.5, height//3)
)

dial_up = pygame.mixer.Sound(
    path.join(img_dir, "dial_up.mp3")
)

huang_rect = huang.get_rect(topleft=(huang_x, huang_y))

# Basket collision rectangle


basket_rect = pygame.Rect(
    huang_rect.x + 30,
    huang_rect.y + 90,
    80,
    35
)

gpu_rect = pygame.Rect(
    random.randint(0, width-gpu_width),
    -150,
    gpu_width,
    gpu_height
)

while running:

    display_surface.fill(white)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            with open("high_score.txt", "w") as file:
                file.write(str(high_score))
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_a] and huang_rect.left >= 0:
        huang_rect.x -= speed

    if keys[pygame.K_d] and huang_rect.right <= width:
        huang_rect.x += speed

    # Move basket along with person
   

    basket_rect.x = huang_rect.x + 30
    basket_rect.y = huang_rect.y + 90

    # Move GPU downwards
    gpu_rect.y += gpu_speed

    # Check collision ONLY with basket
    if gpu_rect.colliderect(basket_rect):

        caught_gpu += 1
        if caught_gpu > high_score:
            high_score = caught_gpu
        dial_up.play()

        gpu_rect.x = random.randint(0, width-gpu_width)
        gpu_rect.y = -150

    # Reset GPU if it reaches bottom
    if gpu_rect.top > height:

        gpu_rect.x = random.randint(0, width-gpu_width)
        gpu_rect.y = -150

    score_text = myfont.render(
        f"Score : {caught_gpu}", True, (0, 0, 255)
    )

    high_score_text = myfont.render(
        f"High Score : {high_score}", True, (255, 0, 0)
    )

    display_surface.blit(huang, huang_rect)
    display_surface.blit(graphics_card, gpu_rect)
    display_surface.blit(score_text, (width-200, 10))
    display_surface.blit(high_score_text, (width-200, 40))

    pygame.display.update()

    clock.tick(fps)

pygame.quit()
