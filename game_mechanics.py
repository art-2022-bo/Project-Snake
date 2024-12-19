import random
import pygame
from window_and_text import *

def generate_fruit(block_size, snake):
	apple_image = pygame.image.load(
		"resources/apple.png")  # Does this image have to be loaded each time the function is called? Good question, probably not //Leo
	
	fruit_x = int(random.randint(0, window_width) / block_size) * block_size
	fruit_y = int(random.randint(0, window_height) / block_size) * block_size
	
	while (fruit_x, fruit_y) in snake:
		fruit_x = int(random.randint(0, window_width) / block_size) * block_size
		fruit_y = int(random.randint(0, window_height) / block_size) * block_size
	
	return apple_image, fruit_x, fruit_y


def generate_game_over(score, block_size):
	image = pygame.image.load("resources/game_background.png")
	window.blit(image, (0, 0))
	draw_grid(block_size)
	font_game_over = pygame.font.SysFont("arialblack", 40)
	font_score = pygame.font.SysFont("arialblack", 25)
	draw_text("GAME OVER", font_game_over, text_color, 240, 295)
	draw_text(f"Score: {score}", font_score, text_color, 300, 350)
	pygame.display.update()
	pygame.time.delay(2200)


def save_scores(high_scores_file, score):
	try:
		with open(high_scores_file, "a") as file:
			file.write(f"{score}\n")
	
	except Exception as e:
		print(f"Error saving score: {e}")
		
		
def show_scores(high_scores_file):
	draw_text("Top 3 High Scores:", font_menu, text_color, 220, 150)
	
	# Attempt to read and process high scores from the file
	with open(high_scores_file, "r") as scores_file:
		lines = scores_file.readlines()  # Read all lines from the file
		scores = []
		for score in lines:
			scores.append(int(score.strip()))
			scores.sort(reverse=True)
	
	for index, score in enumerate(scores[:3]):
		draw_text(f"{index + 1}. {score}", font_menu, text_color, 220, 200 + index * 50)