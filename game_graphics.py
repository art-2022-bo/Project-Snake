from window_and_text import draw_text, window, font_menu, font_exit, text_color
import pygame


def pick_snake(mouse_x_pos, mouse_y_pos, game_background):
	image_snake_1 = pygame.transform.scale(pygame.image.load("resources/yellow_snake_image.png"), (200, 160))
	image_snake_2 = pygame.transform.scale(pygame.image.load("resources/red_snake_image.png"), (170, 180))
	image_snake_3 = pygame.transform.scale(pygame.image.load("resources/white_snake_image.png"), (200, 160))
	
	outline_snake = pygame.transform.scale(pygame.image.load("resources/outline_snake.png"), (200, 160))
	
	window.blit(game_background, (0, 0))
	snake_1 = pygame.Rect(150, 100, 200, 200)
	snake_2 = pygame.Rect(400, 100, 200, 200)  # the position of the second image
	snake_3 = pygame.Rect(275, 350, 200, 200)  # the position of the third image
	
	if snake_1.x + 75 <= mouse_x_pos <= snake_1.x + 130 and snake_1.y + 20 <= mouse_y_pos <= snake_1.y + 95:
		window.blit(outline_snake, (145, 115))
	
	elif snake_1.x + 35 <= mouse_x_pos <= snake_1.x + 170 and snake_1.y + 90 <= mouse_y_pos <= snake_1.y + 155:
		window.blit(outline_snake, (145, 115))
	
	if snake_2.x + 55 <= mouse_x_pos <= snake_2.x + 110 and snake_2.y + 30 <= mouse_y_pos <= snake_2.y + 105:
		window.blit(outline_snake, (395, 115))
	
	elif snake_2.x + 20 <= mouse_x_pos <= snake_2.x + 150 and snake_2.y + 100 <= mouse_y_pos <= snake_2.y + 170:
		window.blit(outline_snake, (395, 115))
	
	if snake_3.x + 75 <= mouse_x_pos <= snake_3.x + 130 and snake_3.y + 20 <= mouse_y_pos <= snake_3.y + 95:
		window.blit(outline_snake, (270, 365))
	
	elif snake_3.x + 35 <= mouse_x_pos <= snake_3.x + 170 and snake_3.y + 90 <= mouse_y_pos <= snake_3.y + 155:
		window.blit(outline_snake, (270, 365))
	
	window.blit(image_snake_1, (145, 115))
	window.blit(image_snake_2, (415, 100))
	window.blit(image_snake_3, (270, 365))
	
	return snake_1, snake_2, snake_3
	
	
def create_start_button(mouse_x_pos, mouse_y_pos):
	start_button_rect = pygame.Rect(240, 376, 248, 59)
	
	if start_button_rect.x <= mouse_x_pos <= start_button_rect.x + 248 and start_button_rect.y <= mouse_y_pos <= start_button_rect.y + 59:
		pygame.draw.rect(window, (180, 180, 180), start_button_rect)
	else:
		pygame.draw.rect(window, (250, 250, 250), start_button_rect)
	
	draw_text("START GAME", font_menu, text_color, start_button_rect.x + 15, start_button_rect.y + 6)
	
	return start_button_rect
	
	
def create_rules_button(mouse_x_pos, mouse_y_pos):
	rules_button_rect = pygame.Rect(240, 464, 248, 59)
	
	if rules_button_rect.x <= mouse_x_pos <= rules_button_rect.x + 248 and rules_button_rect.y <= mouse_y_pos <= rules_button_rect.y + 59:
		pygame.draw.rect(window, (180, 180, 180), rules_button_rect)
	else:
		pygame.draw.rect(window, (250, 250, 250), rules_button_rect)
	
	draw_text("RULES", font_menu, text_color, rules_button_rect.x + 65, rules_button_rect.y + 6)
	
	return rules_button_rect
	
	
def create_scores_button(mouse_x_pos, mouse_y_pos):
	high_scores_button_rect = pygame.Rect(240, 552, 248, 59)
	
	if high_scores_button_rect.x <= mouse_x_pos <= high_scores_button_rect.x + 248 and high_scores_button_rect.y <= mouse_y_pos <= high_scores_button_rect.y + 59:
		pygame.draw.rect(window, (180, 180, 180), high_scores_button_rect)
	else:
		pygame.draw.rect(window, (250, 250, 250), high_scores_button_rect)
	
	draw_text("HIGH SCORES", font_menu, text_color, high_scores_button_rect.x + 10, high_scores_button_rect.y + 6)
	
	return high_scores_button_rect
	
	
def create_exit_button(mouse_x_pos, mouse_y_pos):
	exit_button_rect = pygame.Rect(145, 146, 50, 38)
	
	if exit_button_rect.x <= mouse_x_pos <= exit_button_rect.x + 50 and exit_button_rect.y <= mouse_y_pos <= exit_button_rect.y + 59:
		pygame.draw.rect(window, (180, 180, 180), exit_button_rect)
	else:
		pygame.draw.rect(window, (250, 250, 250), exit_button_rect)
	
	draw_text("EXIT", font_exit, text_color, exit_button_rect.x + 5, exit_button_rect.y + 7)
	
	return exit_button_rect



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