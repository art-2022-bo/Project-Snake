import pygame
from sys import exit
from window_and_text import draw_text, draw_grid, generate_fruit, window, text_color

pygame.init()

# Initialize font after pygame.init()
font = pygame.font.SysFont("arialblack", 40)

# Game variables
game_play = False
head_x = 350  # Coordinates for the snakes head on the X-grid
head_y = 350  # Coordinates for the snakes head on the Y-grid
block_size = 50
snake = [(head_x, head_y), (300, 300)]  # Snake represented as a list of segments (x, y)
direction = "RIGHT"   # Initial direction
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

# Game loop
run = True
while run:
    window.fill((0, 100, 0))
    draw_grid(block_size)

    if game_play:
        # Draw food here
        #pygame.draw.circle(window, (255, 255, 0), fruit_position, 10)
        window.blit(fruit_position[0], (fruit_position[1] - 7, fruit_position[2])) #adds the apple close to the center of a grid-cell

        # Constant movement of the snake? /Lamia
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
            fruit_position = generate_fruit(block_size, snake)
        else:
            snake.pop()
        draw_text(f"Score: {score}", font, text_color, 10, 10)

        # Draw the snake, segment[0], segment[1] are the x and y coordinates of the segment. 
        for segment in snake:
            pygame.draw.rect(window, (0, 255, 0), (segment[0], segment[1], block_size, block_size))

        if (head_x < 0 or head_x >= 750 or head_y < 0 or head_y >= 650 or new_head in snake[1:]):
            game_play = False
            draw_text("Game Over", font, text_color, 250, 150)
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"
            score = 0
        
        # Check for collisions (Have not gotten this to work, I think it has something to do with the snake head being a tuple, but idk)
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
            draw_text("You can't eat yourself stupid...", ("arialblack", 10), text_color, 250, 150)
            head_x = 350
            head_y = 350
            snake = [(head_x, head_y), (300, 300)]
            direction = "RIGHT"
            score = 0

    else:
        draw_text("Press SPACE to start", font, text_color, 150, 250)

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_play = True
            if game_play:  # Control of the direction of Snake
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
    pygame.draw.rect(window, (255, 0, 0), border_top)
    pygame.draw.rect(window, (255, 0, 0), border_bot)
    pygame.draw.rect(window, (255, 0, 0), border_left)
    pygame.draw.rect(window, (255, 0, 0), border_right)

    pygame.display.update()
    pygame.time.Clock().tick(8)  # Controls Snake speed