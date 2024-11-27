import pygame
pygame.init()

window_width = 800
window_height = 800

window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")

game_play = False

font = pygame.font.SysFont("arialblack", 40)
text_color = (0, 0, 0)

def draw_text (text, font, text_color, x, y):
     image = font.render(text, True, text_color)
     window.blit(image, (x,y))

block_size = 50

def draw_grid():
    for x in range(0, window_width, block_size):
        for y in range(0, window_height, block_size):
            rect = pygame.Rect(x, y, block_size, block_size)
            pygame.draw.rect(window, "#FFFFFF", rect, 1)



run = True

while run:
    window.fill((0, 255, 0))
    draw_grid()
    if game_play == True:
        pass                        #Here the code after the game has started can be entered (we think that atleast)
    else:
        draw_text ("Press SPACE to start", font, text_color, 160, 250)

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:     #Here the while checks if we press the space to start the game
                game_play = True    
        if event.type == pygame.QUIT:
            run = False
                
    pygame.display.update()

pygame.quit()

