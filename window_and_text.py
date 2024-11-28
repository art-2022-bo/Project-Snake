import pygame

pygame.init()

# Window settings
window_width = 750
window_height = 650

# Initialize window
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Ultimate Snake Game")

# Text settings
font = pygame.font.SysFont("arialblack", 40)
text_color = (0, 0, 0)

def draw_text(text, font, text_color, pixel_x, pixel_y):
    image = font.render(text, True, text_color)
    window.blit(image, (pixel_x, pixel_y))

def draw_grid():
    for pixel_x in range(0, window_width, 50):
        for pixel_y in range(0, window_height, 50):
            rect = pygame.Rect(pixel_x, pixel_y, 50, 50)
            pygame.draw.rect(window, "#FFFFFF", rect, 1)