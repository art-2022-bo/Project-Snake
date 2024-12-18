import pygame
from sys import exit
from pygame import mixer
from window_and_text import *
#from window_and_text import generate_fruit
from constants import *

pygame.init()

# Game variables
game_play = False
high_scores = False
head_x = 350  # Coordinates for the snakes head on the X-grid
head_y = 350  # Coordinates for the snakes head on the Y-grid
snake = [(head_x, head_y), (300, 300)]  # Snake represented as a list of segments (x, y)
direction = "RIGHT"   # Initial direction
changed_direction = False
Score = 0
High_Scores_File = "high_scores.txt"

fruit_position = generate_fruit(block_size, snake)

pygame.mixer.Channel(0).play(pygame.mixer.Sound("resources/game_music.wav"), (-1)) 
pygame.mixer.Channel(0).set_volume(0.03) # Number changes the volume of the music.

rules = False

snake_design = False
yellow_snake = False
head_yellow = pygame.image.load("resources/yellow_head.png")
body_yellow = pygame.image.load("resources/yellow_body.png")
red_snake = False
head_red = pygame.image.load("resources/red_head.png")
body_red = pygame.image.load("resources/red_body.png")
white_snake = False
head_white = pygame.image.load("resources/white_head.png")
body_white = pygame.image.load("resources/white_body.png")

image_snake_1 = pygame.transform.scale(pygame.image.load("resources/yellow_snake_image.png"), (200, 160))
image_snake_2 = pygame.transform.scale(pygame.image.load("resources/red_snake_image.png"), (170, 180))
image_snake_3 = pygame.transform.scale(pygame.image.load("resources/white_snake_image.png"), (200, 160))

outline_snake = pygame.transform.scale(pygame.image.load("resources/outline_snake.png"), (200, 160))

game_background = pygame.image.load("resources/game_background.png")

rules_image = pygame.image.load("resources/rules_background.png")

SNAKE_SPEED = 5  # Speed in pixels per frame




def save_scores(Score):
    """Save the score to the high scores file."""
    #Error Handling?
    try:
        with open(High_Scores_File, "a") as file:
            file.write(f"{Score}\n")

    except Exception as e:
        print(f"Error saving score: {e}")


# Game loop
run = True
while run:

    if game_play:
        window.blit(game_background, (0, 0))

        changed_direction = False

        draw_grid(block_size)
        #draw_borders()
        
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
        if abs(head_x - fruit_position[1]) < 30 and abs(head_y - fruit_position[2]) < 30:
            Score += 1
            
            pygame.mixer.Channel(1).play(pygame.mixer.Sound("resources/eating_apple.wav"))
            pygame.mixer.Channel(1).set_volume(0.5)

            fruit_position = generate_fruit(block_size, snake)
        else:
            snake.pop()
        draw_text(f"Score: {Score}", font, text_color, 10, 10)

        #Check what snake
        
        if yellow_snake:
            snake_head = head_yellow
            snake_body = body_yellow

        elif red_snake:
            snake_head = head_red
            snake_body = body_red

        elif white_snake:
            snake_head = head_white
            snake_body = body_white
            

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
        snake_head = snake[0]
        collision_with_border = any(border.collidepoint(snake_head) for border in collision_borders)
        collision_with_body = snake_head in snake[1:]
        
        if collision_with_border or collision_with_body:
            pygame.mixer.Channel(2).play(pygame.mixer.Sound("resources/collision_sound.mp3"))
            pygame.mixer.Channel(2).set_volume(0.05)
            save_scores(Score)
            game_play = False
            generate_game_over(Score)
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"
            Score = 0
            white_snake = False
            yellow_snake = False
            red_snake = False


    elif high_scores:
        """Display the high Scores screen."""

        rules_image = pygame.image.load("resources/rules_background.png") 
        window.blit(rules_image, (0, 0))  # High Scores background
        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
                    
        if exit_button.x <= mouse_x_pos <= exit_button.x + 50 and exit_button.y <= mouse_y_pos <= exit_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), exit_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), exit_button)
        draw_text("EXIT", font_exit, text_color, exit_button.x + 5, exit_button.y + 7)

        draw_text("Top 3 High Scores:", font_menu, text_color, 220, 150)

        # Attempt to read and process high scores from the file
        with open(High_Scores_File, "r") as scores_file:
            lines = scores_file.readlines()  # Read all lines from the file
            scores = []
            for score in lines:
                scores.append(int(score.strip()))
                scores.sort(reverse=True)


        for index, score in enumerate(scores[:3]):
            draw_text(f"{index + 1}. {score}", font_menu, text_color, 220, 200 + index * 50)


       

    elif not rules: 
        # Add the background to the menu
        background_image = generate_background()
        window.blit(background_image, (0, 0))

        # Getting the position of the mouse
        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()

        # Making start button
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

        #Creating high score button
        high_scores_button = pygame.Rect(240, 552, 248, 59)

        if high_scores_button.x <= mouse_x_pos <= high_scores_button.x + 248 and high_scores_button.y <= mouse_y_pos <= high_scores_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), high_scores_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), high_scores_button)

        draw_text("HIGH SCORES", font_menu, text_color, high_scores_button.x + 10, high_scores_button.y + 6)


    elif rules:
        window.blit(rules_image, (0, 0))
        exit_button = pygame.Rect(145, 146, 50, 38)

        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
                    
        if exit_button.x <= mouse_x_pos <= exit_button.x + 50 and exit_button.y <= mouse_y_pos <= exit_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), exit_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), exit_button)

        draw_menu()
    
    # add the option to choose snake character before starting the game
    if snake_design:
        window.blit(game_background, (0, 0))

        snake_1 = window.blit(image_snake_1, (145, 115))
        if snake_1.x + 75 <= mouse_x_pos <= snake_1.x + 130 and snake_1.y + 20 <= mouse_y_pos <= snake_1.y + 95:
            window.blit(outline_snake, (145, 115))
            
        elif snake_1.x + 35 <= mouse_x_pos <= snake_1.x + 170 and snake_1.y + 90 <= mouse_y_pos <= snake_1.y + 155:
            window.blit(outline_snake, (145, 115))

        snake_2 = window.blit(image_snake_2, (415, 100))

        if snake_2.x + 55 <= mouse_x_pos <= snake_2.x + 110 and snake_2.y + 30 <= mouse_y_pos <= snake_2.y + 105:
            window.blit(outline_snake, (395, 115))
            
        elif snake_2.x + 20 <= mouse_x_pos <= snake_2.x + 150 and snake_2.y + 100 <= mouse_y_pos <= snake_2.y + 170:
            window.blit(outline_snake, (395, 115))

        snake_3 = window.blit(image_snake_1, (270, 365))

        if snake_3.x + 75 <= mouse_x_pos <= snake_3.x + 130 and snake_3.y + 20 <= mouse_y_pos <= snake_3.y + 95:
            window.blit(outline_snake, (270, 365))
            
        elif snake_3.x + 35 <= mouse_x_pos <= snake_3.x + 170 and snake_3.y + 90 <= mouse_y_pos <= snake_3.y + 155:
            window.blit(outline_snake, (270, 365))
        
        """
        snake_1 = pygame.Rect(150, 100, 200, 200) #the position of the first image
        if snake_1.x <= mouse_x_pos <= snake_1.x + 200 and snake_1.y <= mouse_y_pos <= snake_1.y + 200:
            pygame.draw.rect(window, (0, 255, 0), snake_1)
        else:
            pygame.draw.rect(window, (250, 250, 250), snake_1)
        
        pygame.draw.rect(window, (255, 255, 255), pygame.Rect(160, 110, 180, 180))

        snake_2 = pygame.Rect(400, 100, 200, 200) #the position of the second image
        if snake_2.x <= mouse_x_pos <= snake_2.x + 200 and snake_2.y <= mouse_y_pos <= snake_2.y + 200:
            pygame.draw.rect(window, (0, 255, 0), snake_2)
        else:
            pygame.draw.rect(window, (250, 250, 250), snake_2)
        
        pygame.draw.rect(window, (255, 255, 255), pygame.Rect(410, 110, 180, 180))

        snake_3 = pygame.Rect(275, 350, 200, 200) #the position of the third image
        if snake_3.x <= mouse_x_pos <= snake_3.x + 200 and snake_3.y <= mouse_y_pos <= snake_3.y + 200:
            pygame.draw.rect(window, (0, 255, 0), snake_3)
        else:
            pygame.draw.rect(window, (250, 250, 250), snake_3)
        
        pygame.draw.rect(window, (255, 255, 255), pygame.Rect(285, 360, 180, 180))
        """

        window.blit(image_snake_1, (145, 115))
        window.blit(image_snake_2, (415, 100))
        window.blit(image_snake_3, (270, 365))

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
            exit_button = pygame.Rect(145, 146, 50, 38)
            if start_button.collidepoint(event.pos):
                snake_design = True
                
            elif high_scores_button.collidepoint(event.pos):
                high_scores = True
                
            elif high_scores and exit_button.collidepoint(event.pos):
                high_scores = False

            elif rules_button.collidepoint(event.pos):
                rules = True
                
            elif exit_button.collidepoint(event.pos):
                rules = False
                            
            elif event.type == pygame.QUIT:
                save_scores(Score)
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
            save_scores(Score)
            pygame.quit()
            exit()

    pygame.display.flip()
    pygame.time.Clock().tick(7)  # Controls Snake speed