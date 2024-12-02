import pygame
from sys import exit
from window_and_text import draw_text, draw_grid, window, font, text_color
# from snake_movement import check_keypress

pygame.init()

game_play = False
x_pos = 350
y_pos = 350
speed = 1
snake_length = 2
run = True

while run:
    window.fill((0, 100, 0))
    draw_grid()

    if game_play:
        pygame.draw.circle(window, (255, 0, 0), (x_pos, y_pos), 10)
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
            x_pos -= speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            x_pos += speed
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            y_pos -= speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            y_pos += speed

    #check_keypress(game_play, speed)

    pygame.display.update()