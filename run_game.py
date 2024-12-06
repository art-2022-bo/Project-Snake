import pygame
import random
from sys import exit
from window_and_text import draw_text, draw_grid, generate_fruit, generate_background, window, text_color

pygame.init()

# Initialize font after pygame.init()
font = pygame.font.SysFont("arialblack", 30)
font_exit = pygame.font.SysFont("arialblack", 15)
font_rules = pygame.font.SysFont("arialblack", 12)

# Game variables
game_play = False
head_x = 350
head_y = 350
block_size = 50
grid_x = head_x / block_size
grid_y = head_y / block_size
snake = [(head_x, head_y), (300, 300)]  # Snake represented as a list of segments (x, y)
direction = "RIGHT"   # Initial direction
# speed = 2  # Speed of the snake
# Create food and position

border_top = pygame.Rect(0, -45, 750, 50)
border_bot = pygame.Rect(0, 645, 750, 50)
border_left = pygame.Rect(-45, 0, 50, 650)
border_right = pygame.Rect(745, 0, 50, 650)

fruit_position = generate_fruit()

#exit_button = pygame.Rect(240, 376, 248, 59)

rules = False
# Game loop
run = True

while run:
    window.fill((0, 100, 0))

    if game_play:

        #Draw grid 
        draw_grid()
        pygame.draw.rect(window, (255, 0, 0), border_top)
        pygame.draw.rect(window, (255, 0, 0), border_bot)
        pygame.draw.rect(window, (255, 0, 0), border_left)
        pygame.draw.rect(window, (255, 0, 0), border_right)

        # Draw food here
        pygame.draw.circle(window, (255, 255, 0), fruit_position, 10)

        # Move the snake
        head_x, head_y = snake[0]
        if direction == "UP":
            head_y -= block_size
        elif direction == "DOWN":
            head_y += block_size
        elif direction == "LEFT":
            head_x -= block_size
        elif direction == "RIGHT":
            head_x += block_size

        # Add new head to the snake
        new_head = (head_x, head_y)
        snake.insert(0, new_head)

        # Check if snake eats food
        if abs(head_x - fruit_position[0]) < 30 and abs(head_y - fruit_position[1]) < 30:
            fruit_position = generate_fruit()
        else: 
            snake.pop()    

        # Draw the snake
        for segment in snake:
            pygame.draw.rect(window, (0, 255, 0), (segment[0], segment[1], 50, 50))

        # Check for collisions
        if (head_x < 0 or head_x >= 750 or head_y < 0 or head_y >= 650 or new_head in snake[1:]):
            game_play = False
            draw_text("Game Over", font, text_color, 250, 150)
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"

    elif game_play == False and rules == False: 
        # add the background to the menu
        background_image = generate_background()
        window.blit(background_image, (0, 0))

        #getting the position of the mouse
        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()

        #making start button
        start_button = pygame.Rect(240, 376, 248, 59)

        if start_button.x <= mouse_x_pos <= start_button.x + 248 and start_button.y <= mouse_y_pos <= start_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), start_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), start_button)

        draw_text("START GAME", font, text_color, start_button.x + 15, start_button.y + 6)  

        #creating rules button
        rules_button = pygame.Rect(240, 464, 248, 59)

        if rules_button.x <= mouse_x_pos <= rules_button.x + 248 and rules_button.y <= mouse_y_pos <= rules_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), rules_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), rules_button)

        draw_text("RULES", font, text_color, rules_button.x + 15, rules_button.y + 6)  

    elif game_play == False and rules == True:
        rules_image = pygame.image.load("rules_background.png")
        window.blit(rules_image, (0, 0))
        exit_button = pygame.Rect(145, 146, 50, 38)

        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
                    
        if exit_button.x <= mouse_x_pos <= exit_button.x + 50 and exit_button.y <= mouse_y_pos <= exit_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), exit_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), exit_button)

        draw_text("EXIT", font_exit, text_color, exit_button.x + 5, exit_button.y + 7)
        draw_text("Move the snake with the arrow keys,or with the keys W, A, S and D. ", font_rules, text_color, 150, 300)
        draw_text("The snake can only move 90 degrees", font_rules, text_color, 150, 320)
        draw_text("To grow the snake the snakes needs to eat the apples.", font_rules, text_color, 150, 340)
        draw_text("To eat the apples the snake needs to collide with the apples", font_rules, text_color, 150, 360)
        draw_text("If the snake eather craches into the sides of the map", font_rules, text_color, 150, 380)
        draw_text("or craches into it's own body, then it's game over", font_rules, text_color, 150, 400)
        draw_text("Good Luck!", font_rules, text_color, 150, 420)

    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start_button.collidepoint(event.pos):
                game_play = True
                
            if rules_button.collidepoint(event.pos):
                game_play = False
                rules = True
                #while rules:
                        
                for event in pygame.event.get():
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if exit_button.collidepoint(event.pos):
                            game_play == False
                            rules = False

                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()

                #rules_image = pygame.image.load("rules_background.png")
                #rules_image = generate_rules_background()
                #window.blit(rules_image, (0, 0))
                """
                exit_button_surface = pygame.Surface((248,59))
                exit_button = pygame.Rect(240, 376, 248, 59)
                if rules_button.x <= rules_button_x_pos <= rules_button.x + 248 and rules_button.y <= rules_button_y_pos <= rules_button.y + 59:
                    pygame.draw.rect(window, (180, 180, 180), rules_button)
                else:
                    pygame.draw.rect(window, (250, 250, 250), rules_button)
                    """
        if event.type == pygame.KEYDOWN:
            if game_play:  # Change direction
                if event.key == pygame.K_w or event.key == pygame.K_UP:
                    if direction != "DOWN":
                        direction = "UP"
                if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                    if direction != "UP":
                        direction = "DOWN"
                if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                    if direction != "RIGHT":
                        direction = "LEFT"
                if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                    if direction != "LEFT":
                        direction = "RIGHT"
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    pygame.display.update()
    pygame.time.Clock().tick(5)  # Control game speed
