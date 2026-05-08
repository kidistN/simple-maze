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

def draw_mouse(r, c):
    x = c * CELL_SIZE + CELL_SIZE // 2
    y = r * CELL_SIZE + CELL_SIZE // 2
    pygame.draw.circle(screen, RED, (x, y), CELL_SIZE // 6)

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

def generate_maze():
    global north_wall, east_wall, visited, left_open, right_open
    
    # Reset everything
    for r in range(ROWS):
        for c in range(COLS):
            north_wall[r][c] = 1
            east_wall[r][c] = 1
            visited[r][c] = False
    
    # Start at random cell
    start_r = random.randint(0, ROWS - 1)
    start_c = random.randint(0, COLS - 1)
    visited[start_r][start_c] = True
    
    stack = [(start_r, start_c)]
    
    while stack:
        r, c = stack[-1]
        
        # Draw animation
        screen.fill(BACKGROUND)
        draw_walls()
        draw_mouse(r, c)
        pygame.display.flip()
        pygame.time.wait(10)
        
        # Find unvisited neighbors
        neighbors = []
        if r > 0 and not visited[r-1][c]:
            neighbors.append(('up', r-1, c))
        if r < ROWS-1 and not visited[r+1][c]:
            neighbors.append(('down', r+1, c))
        if c > 0 and not visited[r][c-1]:
            neighbors.append(('left', r, c-1))
        if c < COLS-1 and not visited[r][c+1]:
            neighbors.append(('right', r, c+1))
        
        if neighbors:
            direction, nr, nc = random.choice(neighbors)
            
            if direction == 'up':
                north_wall[r][c] = 0
            elif direction == 'down':
                north_wall[nr][nc] = 0
            elif direction == 'left':
                east_wall[r][c-1] = 0
            elif direction == 'right':
                east_wall[r][c] = 0
            
            visited[nr][nc] = True
            stack.append((nr, nc))
        else:
            stack.pop()
    
    # Select random start and end on left/right edges
    for r in range(ROWS):
        left_open[r] = False
        right_open[r] = False
    
    start_row = random.randint(0, ROWS - 1)
    end_row = random.randint(0, ROWS - 1)
    left_open[start_row] = True
    right_open[end_row] = True

def main():
    generate_maze()
    
    pygame.display.set_caption('Maze Generator - Complete! SPACE to Solve, R for New Maze')
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_r:
                    generate_maze()
        
        screen.fill(BACKGROUND)
        draw_walls()
        draw_markers()
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
