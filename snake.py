#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
贪吃蛇游戏 - Snake Game
"""

import pygame
import random
import sys

# 配置
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
FPS = 10

# 颜色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (50, 50, 50)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("贪吃蛇 - Snake Game")
        self.clock = pygame.time.Clock()
        self.reset()
    
    def reset(self):
        self.snake = [(WIDTH//2, HEIGHT//2)]
        self.direction = (CELL_SIZE, 0)
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False
    
    def spawn_food(self):
        while True:
            x = random.randrange(0, WIDTH, CELL_SIZE)
            y = random.randrange(0, HEIGHT, CELL_SIZE)
            if (x, y) not in self.snake:
                return (x, y)
    
    def handle_key(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and self.direction != (0, CELL_SIZE):
                    self.direction = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and self.direction != (0, -CELL_SIZE):
                    self.direction = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and self.direction != (CELL_SIZE, 0):
                    self.direction = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and self.direction != (-CELL_SIZE, 0):
                    self.direction = (CELL_SIZE, 0)
                elif event.key == pygame.K_r and self.game_over:
                    self.reset()
    
    def update(self):
        if self.game_over:
            return
        
        head = (self.snake[0][0] + self.direction[0], 
                self.snake[0][1] + self.direction[1])
        
        # 撞墙
        if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
            self.game_over = True
            return
        
        # 撞自己
        if head in self.snake:
            self.game_over = True
            return
        
        self.snake.insert(0, head)
        
        # 吃食物
        if head == self.food:
            self.score += 1
            self.food = self.spawn_food()
        else:
            self.snake.pop()
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # 画蛇
        for i, segment in enumerate(self.snake):
            color = GREEN if i > 0 else (0, 200, 0)
            pygame.draw.rect(self.screen, color, 
                           (segment[0], segment[1], CELL_SIZE-2, CELL_SIZE-2))
        
        # 画食物
        pygame.draw.rect(self.screen, RED,
                        (self.food[0], self.food[1], CELL_SIZE-2, CELL_SIZE-2))
        
        # 画分数
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # 游戏结束
        if self.game_over:
            over_text = font.render("Game Over! Press R to restart", True, WHITE)
            text_rect = over_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            self.screen.blit(over_text, text_rect)
        
        pygame.display.flip()
    
    def run(self):
        while True:
            self.handle_key()
            self.update()
            self.draw()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
