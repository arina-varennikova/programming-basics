import sys

import pygame
from pygame.math import Vector2  # для определения местоположения змейки

from src.Module import Snake, Fruit, apple, cell_number, cell_size, screen

class MainMenu:
    def __init__(self):
        self.snake = Snake()
        self.fruit = Fruit()
        self.finished = False

    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()

    def draw_elements(self):
        self.draw_grass()
        self.fruit.draw_fruit()
        self.snake.draw_snake()
        self.draw_score()
        if self.finished:
            self.draw_game_over()

    def check_collision(self):
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize()
            self.snake.add_block()

        for block in self.snake.body[1:]:
            if block == self.fruit.pos:
                self.fruit.randomize()

    def check_fail(self):
        head = self.snake.body[0]
        outside_field = not (0 <= head.x < cell_number and 0 <= head.y < cell_number)
        self.finished = outside_field or head in self.snake.body[1:]

    def reset(self):
        self.snake.reset()
        self.fruit.randomize()
        self.finished = False

    def draw_game_over(self):
        message = game_over_font.render("GAME OVER", True, pygame.Color("black"))
        center = screen.get_rect().center
        screen.blit(message, message.get_rect(center=center))

    def draw_grass(self):
        grass_color = (209, 188, 138)
        for row in range(cell_number):
            if row % 2 == 0:
                for col in range(cell_number):
                    if col % 2 == 0:
                        grass_rect = pygame.Rect(col * cell_size, row * cell_size, cell_size, cell_size)
                        pygame.draw.rect(screen, grass_color, grass_rect)
            else:
                for col in range(cell_number):
                    if col % 2 != 0:
                        grass_rect = pygame.Rect(col * cell_size, row * cell_size, cell_size, cell_size)
                        pygame.draw.rect(screen, grass_color, grass_rect)

    def draw_score(self):
        score_text = str(len(self.snake.body) - 3)
        score_surface = game_font.render(score_text, True, (56, 74, 12))
        score_x = int(cell_size * cell_number - 60)
        score_y = int(cell_size * cell_number - 750)
        score_rect = score_surface.get_rect(center=(score_x, score_y))
        apple_rect = apple.get_rect(midright=(score_rect.left, score_rect.centery))
        bg_rect = pygame.Rect(apple_rect.left, apple_rect.top, apple_rect.width + score_rect.width + 6,
                              apple_rect.height)
        pygame.draw.rect(screen, (209, 188, 138), bg_rect)
        screen.blit(score_surface, score_rect)
        screen.blit(apple, apple_rect)
        pygame.draw.rect(screen, (244, 255, 0), bg_rect, 2)

pygame.font.init()
pygame.display.set_caption('Питончик смыкается')
clock = pygame.time.Clock()
game_font = pygame.font.Font('src/Fonts/Country Western Swing Title.ttf', 30)
game_over_font = pygame.font.Font('src/Fonts/A.D. MONO.ttf', 70)

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE, 150)

main_game = MainMenu()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            sys.exit()
        if event.type == SCREEN_UPDATE and not main_game.finished:
            main_game.update()
        if event.type == pygame.KEYDOWN:
            if main_game.finished:
                if event.key == pygame.K_SPACE:
                    main_game.reset()
                continue
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                if main_game.snake.direction.y != 1:
                    main_game.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                if main_game.snake.direction.x != -1:
                    main_game.snake.direction = Vector2(1, 0)
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                if main_game.snake.direction.y != -1:
                    main_game.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                if main_game.snake.direction.x != 1:
                    main_game.snake.direction = Vector2(-1, 0)

    screen.fill((233, 229, 206))
    main_game.draw_elements()
    pygame.display.update()
    clock.tick(120)
