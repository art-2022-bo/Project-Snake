import pygame
from sys import exit
from pygame import mixer
from window_and_text import draw_text, draw_grid, generate_fruit, generate_background, window, text_color

pygame.init()

# Initialize font after pygame.init()
font = pygame.font.SysFont("arialblack", 40)
font_menu = pygame.font.SysFont("arialblack", 30)
font_exit = pygame.font.SysFont("arialblack", 15)
font_rules = pygame.font.SysFont("arialblack", 12)

# Game variables
game_play = False
head_x = 350  # Coordinates for the snakes head on the X-grid
head_y = 350  # Coordinates for the snakes head on the Y-grid
block_size = 50
snake = [(head_x, head_y), (300, 300)]  # Snake represented as a list of segments (x, y)
direction = "RIGHT"   # Initial direction
changed_direction = False
score = 0
# speed = 2  # Speed of the snake
# Create food and position

border_top = pygame.Rect(0, -45, 750, 50)
border_bot = pygame.Rect(0, 645, 750, 50)
border_left = pygame.Rect(-45, 0, 50, 650)
border_right = pygame.Rect(745, 0, 50, 650)

collision_border_top = pygame.Rect(0, -50, 750, 50)
collision_border_bot = pygame.Rect(0, 650, 750, 50)
collision_border_left = pygame.Rect(-50, 0, 50, 650)
collision_border_right = pygame.Rect(750, 0, 50, 650)

collision_borders = (collision_border_bot, collision_border_top, collision_border_right, collision_border_left)

fruit_position = generate_fruit(block_size, snake)

pygame.mixer.Channel(0).play(pygame.mixer.Sound("game_music.wav"), (-1)) #why (-1)?
pygame.mixer.Channel(0).set_volume(0.3)

rules = False

# Game loop
run = True
while run:

    window.fill((0, 100, 0))

    if game_play:

        changed_direction = False

        draw_grid(block_size)
        pygame.draw.rect(window, (255, 0, 0), border_top)
        pygame.draw.rect(window, (255, 0, 0), border_bot)
        pygame.draw.rect(window, (255, 0, 0), border_left)
        pygame.draw.rect(window, (255, 0, 0), border_right)
        # Draw food here
        #pygame.draw.circle(window, (255, 255, 0), fruit_position, 10)
        window.blit(fruit_position[0], (fruit_position[1] - 7, fruit_position[2])) #adds the apple close to the center of a grid-cell
        
        # Constant movement of the snake? /Lamia Yes exactly /Leo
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
            """
            mixer.music.load("eating_apple.wav")
            mixer.music.set_volume(0.7)
            mixer.music.play()
            """
            
            pygame.mixer.Channel(1).play(pygame.mixer.Sound("eating_apple.wav"))
            pygame.mixer.Channel(1).set_volume(0.7)
            #pygame.mixer.Channel(1).play(pygame.mixer.Sound('eating_apple.wav'))
            fruit_position = generate_fruit(block_size, snake)
        else:
            snake.pop()
        draw_text(f"Score: {score}", font, text_color, 10, 10)

        # Draw the snake, segment[0], segment[1] are the x and y coordinates of the segment. 
        for segment in snake:
            pygame.draw.rect(window, (0, 255, 0), (segment[0], segment[1], block_size, block_size))

        
        
        # Check for collisions
        snake_head = snake[0]
        collision_with_border = any(border.collidepoint(snake_head) for border in collision_borders)
        collision_with_body = snake_head in snake[1:]

        if collision_with_border:
            game_play = False
            draw_text("Game Over", font, text_color, 250, 150)
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"
            score = 0
        elif collision_with_body:
            game_play = False
            draw_text("You can't eat yourself stupid...", (font), text_color, 250, 150)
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
        rules_image = pygame.image.load("rules_background.png")
        window.blit(rules_image, (0, 0))
        exit_button = pygame.Rect(145, 146, 50, 38)

        mouse_x_pos, mouse_y_pos = pygame.mouse.get_pos()
                    
        if exit_button.x <= mouse_x_pos <= exit_button.x + 50 and exit_button.y <= mouse_y_pos <= exit_button.y + 59:
            pygame.draw.rect(window, (180, 180, 180), exit_button)
        else:
            pygame.draw.rect(window, (250, 250, 250), exit_button)

        draw_text("EXIT", font_exit, text_color, exit_button.x + 5, exit_button.y + 7)
        draw_text("Move the snake with the arrow keys, or with the keys W, A, S and D. ", font_rules, text_color, 157, 300)
        draw_text("The snake can only move 90 degrees", font_rules, text_color, 245, 320)
        draw_text("To grow the snake the snake needs to eat the apples.", font_rules, text_color, 200, 340)
        draw_text("To eat the apples the snake needs to collide with the apples", font_rules, text_color, 180, 360)
        draw_text("If the snake eather craches into the sides of the map", font_rules, text_color, 200, 380)
        draw_text("or craches into it's own body, then it's game over.", font_rules, text_color, 215, 400)
        draw_text("Good Luck!", font_rules, text_color, 330, 420)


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
    pygame.time.Clock().tick(5)  # Controls Snake speed