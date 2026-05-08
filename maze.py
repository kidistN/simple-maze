import pygame
import random
import sys

# Constants 
ROWS = 15
COLS = 25
CELL_SIZE = 35
WIDTH = COLS * CELL_SIZE
HEIGHT = ROWS * CELL_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
DARK_RED = (200, 50, 50)
BLUE = (50, 50, 255)
DARK_BLUE = (0, 0, 150)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
GRAY = (100, 100, 100)
BACKGROUND = (30, 30, 50)

# Initalizing pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Maze Generator & Solver')
clock = pygame.time.Clock()
font = pygame.font.Font(None, 24)

# Data structure setting
north_wall = [[1 for c in range(COLS)] for r in range(ROWS)]
east_wall = [[1 for c in range(COLS)] for r in range(ROWS)]
visited = [[False for c in range(COLS)] for r in range(ROWS)]

left_open = [False for r in range(ROWS)]
right_open = [False for r in range(ROWS)]

solved_path = []
dead_ends = []

# Helper functions
def draw_cell(r, c, color):
    x = c * CELL_SIZE
    y = r * CELL_SIZE
    rect = pygame.Rect(x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4)
    pygame.draw.rect(screen, color, rect)

def draw_walls():
    for r in range(ROWS):
        for c in range(COLS):
            if north_wall[r][c]:
                x = c * CELL_SIZE
                y = r * CELL_SIZE
                pygame.draw.line(screen, WHITE, (x, y), (x + CELL_SIZE, y), 2)
    
    for r in range(ROWS):
        for c in range(COLS):
            if east_wall[r][c]:
                x = (c + 1) * CELL_SIZE
                y = r * CELL_SIZE
                pygame.draw.line(screen, WHITE, (x, y), (x, y + CELL_SIZE), 2)

def draw_markers():
    for r in range(ROWS):
        if left_open[r]:
            x = 10
            y = r * CELL_SIZE + CELL_SIZE // 2 - 5
            text = font.render("S", True, GREEN)
            screen.blit(text, (x, y))
            break
    
    for r in range(ROWS):
        if right_open[r]:
            x = WIDTH - 20
            y = r * CELL_SIZE + CELL_SIZE // 2 - 5
            text = font.render("E", True, YELLOW)
            screen.blit(text, (x, y))
            break

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        screen.fill(BACKGROUND)
        draw_walls()
        draw_markers()
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
