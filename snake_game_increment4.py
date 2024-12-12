import pygame
from sys import exit
from pygame import mixer
from window_and_text import *
from constants import *

pygame.init()

# Game variables
game_play = False
head_x = 350  # Coordinates for the snakes head on the X-grid
head_y = 350  # Coordinates for the snakes head on the Y-grid
block_size = 50
snake = [(head_x, head_y), (300, 300)]  # Snake represented as a list of segments (x, y)
direction = "RIGHT"   # Initial direction
changed_direction = False
score = 0

fruit_position = generate_fruit(block_size, snake)

pygame.mixer.Channel(0).play(pygame.mixer.Sound("resources/game_music.wav"), (-1)) #why (-1)?
pygame.mixer.Channel(0).set_volume(0.2)

rules = False
speed = 5  # Speed in pixels per frame
dx, dy = 0, 0
# Game loop
run = True
while run:
    #window.fill((0, 100, 0))
    game_background = pygame.image.load("resources/game_background.png")
    window.blit(game_background, (0, 0))

    if game_play:

        changed_direction = False

        draw_grid(block_size)
        draw_borders()
        # Draw food here
        #pygame.draw.circle(window, (255, 255, 0), fruit_position, 10)
        window.blit(fruit_position[0], (fruit_position[1] - 7, fruit_position[2])) #adds the apple close to the center of a grid-cell
        
        # Moves the snake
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
        if abs(head_x - fruit_position[1]) < 30 and abs(head_y - fruit_position[2]) < 30:
            score += 1
            
            pygame.mixer.Channel(1).play(pygame.mixer.Sound("resources/eating_apple.wav"))
            pygame.mixer.Channel(1).set_volume(0.5)
            #pygame.mixer.Channel(1).play(pygame.mixer.Sound('eating_apple.wav'))
            fruit_position = generate_fruit(block_size, snake)
        else:
            snake.pop()
        draw_text(f"Score: {score}", font, text_color, 10, 10)

        #draw the head that rotates.
        head_image = pygame.image.load("snake_head.png")
        if direction == "UP":
            window.blit(head_image, (snake[0][0], snake[0][1]))
        if direction == "LEFT":
            head_left = pygame.transform.rotate(head_image, 90)
            window.blit(head_left, (snake[0][0], snake[0][1]))
        if direction == "DOWN":
            head_down = pygame.transform.rotate(head_image, 180)
            window.blit(head_down, (snake[0][0], snake[0][1]))
        if direction == "RIGHT":
            head_right = pygame.transform.rotate(head_image, 270)
            window.blit(head_right, (snake[0][0], snake[0][1]))

        # Draw the snake, segment[0], segment[1] are the x and y coordinates of the segment.
        for segment in snake[1:]:
            #pygame.draw.rect(window, (255, 0, 0), (segment[0], segment[1], block_size, block_size))
            body_image = pygame.image.load("snake_body.png")
            #window.blit(body_image, (segment[0], segment[1], block_size, block_size))
            if direction == "UP":
                window.blit(body_image, (segment[0], segment[1], block_size, block_size))
            if direction == "LEFT":
                body_left = pygame.transform.rotate(body_image, 90)
                window.blit(body_left, (segment[0], segment[1], block_size, block_size))
            if direction == "DOWN":
                body_down = pygame.transform.rotate(body_image, 180)
                window.blit(body_down, (segment[0], segment[1], block_size, block_size))
            if direction == "RIGHT":
                body_right = pygame.transform.rotate(body_image, 270)
                window.blit(body_right, (segment[0], segment[1], block_size, block_size))

        
        # Check for collisions
        snake_head = snake[0]
        collision_with_border = any(border.collidepoint(snake_head) for border in collision_borders)
        collision_with_body = snake_head in snake[1:]
        
        if collision_with_border or collision_with_body:
            game_play = False
            generate_game_over()
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"
            score = 0

    elif not rules: 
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

        draw_text("START GAME", font_menu, text_color, start_button.x + 15, start_button.y + 6)  

        #creating rules button
        rules_button = pygame.Rect(240, 464, 248, 59)

        if rules_button.x <= mouse_x_pos <= rules_button.x + 248 and rules_button.y <= mouse_y_pos <= rules_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), rules_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), rules_button)

        draw_text("RULES", font_menu, text_color, rules_button.x + 65, rules_button.y + 6)  

    elif rules:
        rules_image = pygame.image.load("resources/rules_background.png")
        window.blit(rules_image, (0, 0))
        exit_button = pygame.Rect(145, 146, 50, 38)

        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
                    
        if exit_button.x <= mouse_x_pos <= exit_button.x + 50 and exit_button.y <= mouse_y_pos <= exit_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), exit_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), exit_button)

        draw_text("EXIT", font_exit, text_color, exit_button.x + 5, exit_button.y + 7)
        draw_text("Move the snake with the arrow keys, or with the keys W, A, S and D. ", font_rules, text_color, 157, 270)
        draw_text("The snake can only move 90 degrees", font_rules, text_color, 245, 290)
        draw_text("To grow the snake the snake needs to eat the apples.", font_rules, text_color, 200, 310)
        draw_text("To eat the apples the snake needs to collide with the apples", font_rules, text_color, 180, 330)
        draw_text("If the snake eather craches into the sides of the map", font_rules, text_color, 200, 350)
        draw_text("or craches into it's own body, then it's game over.", font_rules, text_color, 215, 370)
        draw_text("Good Luck!", font_rules, text_color, 330, 390)


    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            exit_button = pygame.Rect(145, 146, 50, 38)
            if start_button.collidepoint(event.pos):
                game_play = True
                
            elif rules_button.collidepoint(event.pos):
                rules = True
                
            elif exit_button.collidepoint(event.pos):
                rules = False
                            
            elif event.type == pygame.QUIT:
                pygame.quit()
                exit()
              
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_play = True
            if game_play and not changed_direction:  # Control of the direction of Snake
                if event.key == pygame.K_w or event.key == pygame.K_UP:
                    changed_direction = True
                    if direction != "DOWN":
                        direction = "UP"
                if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                    changed_direction = True
                    if direction != "UP":
                        direction = "DOWN"
                if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                    changed_direction = True
                    if direction != "RIGHT":
                        direction = "LEFT"
                if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                    changed_direction = True
                    if direction != "LEFT":
                        direction = "RIGHT"
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    pygame.display.update()
    pygame.time.Clock().tick(7)  # Controls Snake speed