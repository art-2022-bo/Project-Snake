import pygame
import random

pygame.init()

# Window settings
window_width = 750
window_height = 650

# Initialize window
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")


text_color = (0, 0, 0)

def draw_text(text, font, text_color, pixel_x, pixel_y):
    image = font.render(text, True, text_color)
    window.blit(image, (pixel_x, pixel_y))

def draw_grid(block_size):
    for pixel_x in range(0, window_width, block_size):
        for pixel_y in range(0, window_height, block_size):
            rect = pygame.Rect(pixel_x, pixel_y, block_size, block_size)
            pygame.draw.rect(window, "#FFFFFF", rect, 1)

def generate_fruit(block_size, snake):
    apple_image = pygame.image.load("resources/apple.png")   # Does this image have to be loaded each time the function is called?
    
    fruit_x = int(random.randint(0, window_width )/block_size) * block_size
    fruit_y = int(random.randint(0, window_height)/block_size) * block_size
    
    while (fruit_x, fruit_y) in snake:
        fruit_x = int(random.randint(0, window_width) / block_size) * block_size
        fruit_y = int(random.randint(0, window_height) / block_size) * block_size
        
    return (apple_image, fruit_x, fruit_y)

def generate_background():
    background_image = pygame.image.load("background.png")
    return background_image

def generate_game_over():
    image = pygame.image.load("game_over_temp.png")
    window.blit(image, (55, 30))
    font = pygame.font.SysFont("arialblack", 50)
    draw_text("", font, text_color, 250, 290)
    pygame.display.update()
    pygame.time.delay(150)
    