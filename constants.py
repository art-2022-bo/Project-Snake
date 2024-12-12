# Don't know if we'll actually use this, or have everything in the windown and text file, and rename it to something else. 

import pygame

border_top = pygame.Rect(0, -45, 750, 50)
border_bot = pygame.Rect(0, 645, 750, 50)
border_left = pygame.Rect(-45, 0, 50, 650)
border_right = pygame.Rect(745, 0, 50, 650)

collision_border_top = pygame.Rect(0, -50, 750, 50)
collision_border_bot = pygame.Rect(0, 650, 750, 50)
collision_border_left = pygame.Rect(-50, 0, 50, 650)
collision_border_right = pygame.Rect(750, 0, 50, 650)
collision_borders = (collision_border_bot, collision_border_top, collision_border_right, collision_border_left)

