import pygame
from sys import exit  #Imported a module (exit) from package sys that would allow us to exit the program completely

pygame.init()

window_width = 750
window_height = 750

window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")

game_play = False

font = pygame.font.SysFont("arialblack", 40)
text_color = (0, 0, 0)

def draw_text (text, font, text_color, pixel_x, pixel_y):
     image = font.render(text, True, text_color)
     window.blit(image, (pixel_x, pixel_y))

block_size = 50
starting_x = 350
starting_y = 350

player = pygame.Rect((starting_x, starting_y, 50, 50))

def draw_grid():
    for pixel_x in range(0, window_height, block_size):
        for pixel_y in range(0, window_width, block_size):
            rect = pygame.Rect(pixel_x, pixel_y, block_size, block_size)
            pygame.draw.rect(window, "#FFFFFF", rect, 1)
            


run = True

while run:
    window.fill((0, 255, 0))
    draw_grid()
    if game_play == True:
        pygame.draw.rect(window, (255, 0, 0), player)
        
        key = pygame.key.get_pressed()
        if key[pygame.K_a] or key[pygame.K_LEFT]:
            player.move_ip(-1, 0)
        elif key[pygame.K_d] or key[pygame.K_RIGHT]:
            player.move_ip(1, 0)
        elif key[pygame.K_w] or key[pygame.K_UP]:
            player.move_ip(0, -1)
        elif key[pygame.K_s] or key[pygame.K_DOWN]:
            player.move_ip(0, 1)
       
    else:
        draw_text ("Press SPACE to start", font, text_color, 150, 250)

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:     #Here the while checks if we press the space to start the game
                game_play = True
        if event.type == pygame.QUIT:
            pygame.quit()                   #changes to run = false, exits the while loop and cleans possible left-over resources
            exit()                          # exist the program completely before running the line outside the for loop
            
    pygame.display.update()

