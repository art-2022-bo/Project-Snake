import pygame
from sys import exit

pygame.init()

window_width = 750
window_height = 650

window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")

border_top = pygame.Rect(0, -45, 750, 50)
border_bot = pygame.Rect(0, 645, 750, 50)
border_left = pygame.Rect(-45, 0, 50, 650)
border_right = pygame.Rect(745, 0, 50, 650)

borders = (border_bot, border_top, border_right, border_left)

game_play = False

font = pygame.font.SysFont("arialblack", 40)
text_color = (0, 0, 0)

def draw_text(text, font, text_color, pixel_x, pixel_y):
    image = font.render(text, True, text_color)
    window.blit(image, (pixel_x, pixel_y))

starting_x = 350
starting_y = 350

speed = 1

def draw_grid():
    for pixel_x in range(0, window_width, 50):
        for pixel_y in range(0, window_height, 50):
            rect = pygame.Rect(pixel_x, pixel_y, 50, 50)
            pygame.draw.rect(window, GREEN, rect, 1)

#define colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

#player = pygame.draw.circle(window, RED, (starting_x, starting_y), 10)

player = pygame.Rect(starting_x, starting_y, 50, 50)

run = True
while run:
    window.fill((0, 100, 0)) 
    draw_grid()

    if game_play:

        #pygame.draw.circle(window, RED, (starting_x, starting_y), 10)
        player = pygame.Rect(starting_x, starting_y, 50, 50)
        pygame.draw.rect(window, RED, player)

    else:

        draw_text("Press SPACE to start", font, text_color, 150, 250)
        

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_play = True
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()


    #collide = pygame.Rect.colliderect(player, border_bot)

    #if collide:
        #draw_text("Game Over", font, text_color, 150, 250)
    
    for border in borders:
        if player.colliderect(border):
            draw_text("Game Over", font, text_color, 250, 250)
            game_play = False

 #draw rectangles/borders
    pygame.draw.rect(window, RED, border_top)
    pygame.draw.rect(window, RED, border_bot)
    pygame.draw.rect(window, RED, border_left)
    pygame.draw.rect(window, RED, border_right)

    keys = pygame.key.get_pressed()
    if game_play:
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            starting_x -= speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            starting_x += speed
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            starting_y -= speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            starting_y += speed
    if event.type == pygame.QUIT:
        pygame.quit()
        exit()
    pygame.display.update()