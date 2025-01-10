from sys import exit
from game_graphics import *
from game_mechanics import *

pygame.init()


direction = "RIGHT"
head_x = 350
head_y = 350
score = 0
block_size = 50
snake = [(350, 350), (300, 300)]
high_scores_file = "high_scores.txt"
fruit_position = generate_fruit(block_size, snake)

rules = False
high_scores = False
changed_direction = False
game_play = False

snake_design = False
yellow_snake = False
red_snake = False
white_snake = False

pygame.mixer.Channel(0).play(pygame.mixer.Sound("resources/game_music.wav"), (-1)) 
pygame.mixer.Channel(0).set_volume(0.03) # Number changes the volume of the music.

game_background = pygame.image.load("resources/game_background.png")
info_background = pygame.image.load("resources/rules_background.png")

mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
exit_button = create_exit_button(mouse_x_pos, mouse_y_pos)

# Game loop
run = True
while run:
    
    # Getting the position of the mouse
    mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
    
    if game_play:
        window.blit(game_background, (0, 0))
        
        changed_direction = False
        draw_grid(block_size)
        
        # Draw food here
        window.blit(fruit_position[0], (fruit_position[1] - 7, fruit_position[2])) # Adds the apple close to the center of a grid-cell
        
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
        if abs(snake[0][0] - fruit_position[1]) < 30 and abs(snake[0][1] - fruit_position[2]) < 30:
            score += 1
            
            pygame.mixer.Channel(1).play(pygame.mixer.Sound("resources/eating_apple.wav"))
            pygame.mixer.Channel(1).set_volume(0.5)

            fruit_position = generate_fruit(block_size, snake)
            
        else:
            snake.pop()
        draw_text(f"Score: {score}", font, text_color, 10, 10)
        
        if yellow_snake:
            snake_head = pygame.image.load("resources/yellow_head.png")
            snake_body = pygame.image.load("resources/yellow_body.png")
    
        elif red_snake:
            snake_head = pygame.image.load("resources/red_head.png")
            snake_body = pygame.image.load("resources/red_body.png")
    
        elif white_snake:
            snake_head = pygame.image.load("resources/white_head.png")
            snake_body = pygame.image.load("resources/white_body.png")
        
        # Draw the head that rotates.
        if direction == "UP":
            window.blit(snake_head, (snake[0][0], snake[0][1]))
        if direction == "LEFT":
            head_left = pygame.transform.rotate(snake_head, 90)
            window.blit(head_left, (snake[0][0], snake[0][1]))
        if direction == "DOWN":
            head_down = pygame.transform.rotate(snake_head, 180)
            window.blit(head_down, (snake[0][0], snake[0][1]))
        if direction == "RIGHT":
            head_right = pygame.transform.rotate(snake_head, 270)
            window.blit(head_right, (snake[0][0], snake[0][1]))

        # Draw the body of the snake, segment[0], segment[1] are the x and y coordinates of the segment.
        for segment in snake[1:]:
            window.blit(snake_body, (segment[0], segment[1], block_size, block_size))
        
        # Check for collisions
        snake_head_game = snake[0]
        collision_with_border = any(border.collidepoint(snake_head_game) for border in collision_borders)
        collision_with_body = snake_head_game in snake[1:]
        
        if collision_with_border or collision_with_body:
            pygame.mixer.Channel(2).play(pygame.mixer.Sound("resources/collision_sound.mp3"))
            pygame.mixer.Channel(2).set_volume(0.05)
            save_scores(high_scores_file, score)
            game_play = False
            generate_game_over(score, block_size)
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"
            score = 0
            white_snake = False
            yellow_snake = False
            red_snake = False
        
    elif high_scores:
        info_background = pygame.image.load("resources/rules_background.png")
        window.blit(info_background, (0, 0))  # High Scores background
        
        exit_button = create_exit_button(mouse_x_pos, mouse_y_pos)
        show_scores(high_scores_file)
        
    elif rules:
        window.blit(info_background, (0, 0))
        exit_button = create_exit_button(mouse_x_pos, mouse_y_pos)

        draw_menu()  #Later changed to draw_rules()
    
    else:
        # Add the background to the menu
        background_image = generate_background()
        window.blit(background_image, (0, 0))
        
        start_button = create_start_button(mouse_x_pos, mouse_y_pos)  # Rendering START button
        rules_button = create_rules_button(mouse_x_pos, mouse_y_pos)  # Rendering RULES button
        scores_button = create_scores_button(mouse_x_pos, mouse_y_pos)  # Rendering SCORES button
    
    # add the option to choose snake character before starting the game
    if snake_design:
        snake_1, snake_2, snake_3 = pick_snake(mouse_x_pos, mouse_y_pos, game_background)

        #checks if one of the squares is clicked on and what snakedesign that schould be implemented
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if snake_1.collidepoint(event.pos):
                    snake_design = False
                    yellow_snake = True
                    game_play = True

                elif snake_2.collidepoint(event.pos):
                    snake_design = False
                    red_snake = True
                    game_play = True

                elif snake_3.collidepoint(event.pos):
                    snake_design = False
                    white_snake = True
                    game_play = True
                
            elif event.type == pygame.QUIT:
                pygame.quit()
                exit()
    
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start_button.collidepoint(event.pos):
                snake_design = True
            
            elif rules_button.collidepoint(event.pos):
                rules = True
            
            elif exit_button.collidepoint(event.pos):
                rules = False
                high_scores = False
                
            elif scores_button.collidepoint(event.pos):
                high_scores = True
                
            elif event.type == pygame.QUIT:
                save_scores(score)
                pygame.quit()
                exit()
        
        if event.type == pygame.KEYDOWN:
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
            save_scores(high_scores_file, score)
            pygame.quit()
            exit()

    pygame.display.flip()
    pygame.time.Clock().tick(7)  # Controls Snake speed