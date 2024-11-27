import pygame
from sys import exit

pygame.init()


def window():
    window_width = 750
    window_height = 650

    window = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Ultimate Snake Game")
    font = pygame.font.SysFont("arialblack", 40)
    text_color = (0, 0, 0)

def draw_grid(window_width, window_height):
    for pixel_x in range(0, window_width, 50):
        for pixel_y in range(0, window_height, 50):
            rect = pygame.Rect(pixel_x, pixel_y, 50, 50)
            pygame.draw.rect(window, "#FFFFFF", rect, 1)    

def draw_text(text, font, text_color, pixel_x, pixel_y):
    image = font.render(text, True, text_color)
    window.blit(image, (pixel_x, pixel_y))

    starting_x = 350
    starting_y = 350

speed = 1

game_play = False

run = True

while run:
    window.fill((0, 100, 0)) 
    draw_grid()

    if game_play:

        pygame.draw.circle(window, (255, 0, 0), (starting_x, starting_y), 10)

    else:

        draw_text("Press SPACE to start", font, text_color, 150, 250)


    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_play = True
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

 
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
