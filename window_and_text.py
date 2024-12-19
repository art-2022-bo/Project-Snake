import pygame
import random

pygame.init()

# Window settings
window_width = 750
window_height = 650

# Initialize window
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")

# Initialize borders detecting collision
collision_border_top = pygame.Rect(0, -50, 750, 50)
collision_border_bot = pygame.Rect(0, 650, 750, 50)
collision_border_left = pygame.Rect(-50, 0, 50, 650)
collision_border_right = pygame.Rect(750, 0, 50, 650)
collision_borders = (collision_border_bot, collision_border_top, collision_border_right, collision_border_left)

#scoreboard = pygame.Rect(0, 0, window_width, window_height // 3)
#pygame.draw.rect(window, (255, 0, 0), scoreboard)                      # potential scoreboard

# Font and text settings
font = pygame.font.SysFont("arialblack", 40)
font_menu = pygame.font.SysFont("arialblack", 30)
font_exit = pygame.font.SysFont("arialblack", 15)
font_rules = pygame.font.SysFont("arialblack", 12)
text_color = (0, 0, 0)

def draw_text(text, font, text_color, pixel_x, pixel_y):
    image = font.render(text, True, text_color)
    window.blit(image, (pixel_x, pixel_y))


def draw_grid(block_size):
    for pixel_x in range(0, window_width, block_size):
        for pixel_y in range(0, window_height, block_size):
            rect = pygame.Rect(pixel_x, pixel_y, block_size, block_size)
            pygame.draw.rect(window, "#FFFFFF", rect, 1)


def generate_background():
    background_image = pygame.image.load("resources/background.png")
    return background_image


def draw_menu():
    #draw_text("EXIT", font_exit, text_color, exit_button.x + 5, exit_button.y + 7)
    draw_text("Move the snake with the arrow keys, or with the keys W, A, S and D. ", font_rules, text_color, 157, 270)
    draw_text("The snake can only move 90 degrees", font_rules, text_color, 245, 290)
    draw_text("To grow the snake the snake needs to eat the apples.", font_rules, text_color, 200, 310)
    draw_text("To eat the apples the snake needs to collide with the apples", font_rules, text_color, 180, 330)
    draw_text("If the snake eather craches into the sides of the map", font_rules, text_color, 200, 350)
    draw_text("or craches into it's own body, then it's game over.", font_rules, text_color, 215, 370)
    draw_text("Good Luck!", font_rules, text_color, 330, 390)
    
#def draw_borders():
#    pygame.draw.rect(window, (150, 75, 0), border_top)
#    pygame.draw.rect(window, (150, 75, 0), border_bot)
#    pygame.draw.rect(window, (150, 75, 0), border_left)
#    pygame.draw.rect(window, (150, 75, 0), border_right)