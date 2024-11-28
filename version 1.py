import pygame
from sys import exit
import random

pygame.init()

### GAME DISPLAY
window_width = 750
window_height = 650

window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")


### BORDER FOR THE COLLISION
border_top = pygame.Rect(0, -45, 750, 50)
border_bot = pygame.Rect(0, 645, 750, 50)
border_left = pygame.Rect(-45, 0, 50, 650)
border_right = pygame.Rect(745, 0, 50, 650)

borders = (border_bot, border_top, border_right, border_left)


## TEXT AND FONT
font = pygame.font.SysFont("arialblack", 40)
text_color = (0, 0, 0)

def draw_text(text, font, text_color, pixel_x, pixel_y):
    image = font.render(text, True, text_color)
    window.blit(image, (pixel_x, pixel_y))


## GRID IE. BACKGROUND
def draw_grid():
    for pixel_x in range(0, window_width, 50):
        for pixel_y in range(0, window_height, 50):
            rect = pygame.Rect(pixel_x, pixel_y, 50, 50)
            pygame.draw.rect(window, GREEN, rect, 1)


## DEFINED COLORS
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)


## STARTING POSITION, BLOCK-SIZE & SPEED FOR SNAKE
starting_x = 350
starting_y = 350
block_size = 50
#speed = 1


## DECLARING GRID-COORDINATES
grid_x = starting_x / block_size
grid_y = starting_y / block_size


## DECLARES AND INITIALIZE PLAYER SHAPE
#player = pygame.draw.circle(window, RED, (starting_x, starting_y), 10)
player = pygame.Rect(starting_x, starting_y, block_size, block_size)

# adding the fruit
# loading the apple
apple = pygame.image.load("apple.png")

# get a rectangle surrounding the apple image
apple_rect = apple.get_rect()

# random position the apple image
x_random = int(random.randint(0, window_width)/block_size) * block_size
y_random = int(random.randint(0, window_height)/block_size) * block_size

### THE GAME ###

game_play = False
run = True

while run:
    
    ## BACKGROUND
    window.fill((0, 100, 0)) 
    draw_grid()

    if game_play:
        # pygame.draw.circle(window, RED, (starting_x, starting_y), 10)
        pygame.draw.rect(window, RED, player)

        # add the apple to the window
        window.blit(apple, (x_random - 7, y_random)) #adds the apple close to the center of a grid 
        
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                    grid_x -= 1
                elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                    grid_x += 1
                elif event.key == pygame.K_w or event.key == pygame.K_UP:
                    grid_y -= 1
                elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                    grid_y += 1
                
                player.x = grid_x * block_size
                player.y = grid_y * block_size
            
            elif event.type == pygame.QUIT:
                pygame.quit()  # changes to run = false, exits the while loop and cleans possible left-over resources
                exit()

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

 ## DRAW RECTANGLES AND BORDERS
    pygame.draw.rect(window, RED, border_top)
    pygame.draw.rect(window, RED, border_bot)
    pygame.draw.rect(window, RED, border_left)
    pygame.draw.rect(window, RED, border_right)

    
    pygame.display.update()
