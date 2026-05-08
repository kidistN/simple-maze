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
    
    # Draw left boundary
    for r in range(ROWS):
        if not left_open[r]:
            y = r * CELL_SIZE
            pygame.draw.line(screen, WHITE, (0, y), (0, y + CELL_SIZE), 2)
    
    # Draw right boundary
    for r in range(ROWS):
        if not right_open[r]:
            y = r * CELL_SIZE
            x = WIDTH
            pygame.draw.line(screen, WHITE, (x, y), (x, y + CELL_SIZE), 2)
    
    # Draw bottom boundary
    pygame.draw.line(screen, WHITE, (0, HEIGHT), (WIDTH, HEIGHT), 2)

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

def draw_info():
    y_offset = HEIGHT - 25
    text1 = font.render("SPACE: Solve | R: New Maze | ESC: Exit", True, GRAY)
    screen.blit(text1, (10, y_offset))
    
    if solved_path:
        text2 = font.render("SOLVED! ✓", True, GREEN)
        screen.blit(text2, (WIDTH - 100, y_offset))

def generate_maze():
    global north_wall, east_wall, visited, left_open, right_open
    
    for r in range(ROWS):
        for c in range(COLS):
            north_wall[r][c] = 1
            east_wall[r][c] = 1
            visited[r][c] = False
    
    start_r = random.randint(0, ROWS - 1)
    start_c = random.randint(0, COLS - 1)
    visited[start_r][start_c] = True
    
    stack = [(start_r, start_c)]
    
    while stack:
        r, c = stack[-1]
        
        screen.fill(BACKGROUND)
        draw_walls()
        draw_mouse(r, c)
        pygame.display.flip()
        pygame.time.wait(10)
        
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
    
    for r in range(ROWS):
        left_open[r] = False
        right_open[r] = False
    
    start_row = random.randint(0, ROWS - 1)
    end_row = random.randint(0, ROWS - 1)
    left_open[start_row] = True
    right_open[end_row] = True

def solve_maze():
    global solved_path, dead_ends
    
    solved_path = []
    dead_ends = []
    solver_visited = [[False for c in range(COLS)] for r in range(ROWS)]
    
    start_r = 0
    end_r = 0
    for r in range(ROWS):
        if left_open[r]:
            start_r = r
        if right_open[r]:
            end_r = r
    
    stack = [(start_r, 0)]
    solver_visited[start_r][0] = True
    
    while stack:
        r, c = stack[-1]
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
        
        screen.fill(BACKGROUND)
        draw_walls()
        draw_markers()
        draw_info()
        
        for pr, pc in stack:
            draw_cell(pr, pc, DARK_RED)
        
        for dr, dc in dead_ends:
            draw_cell(dr, dc, DARK_BLUE)
        
        draw_mouse(r, c)
        pygame.display.flip()
        pygame.time.wait(20)
        
        if r == end_r and c == COLS - 1:
            solved_path = list(stack)
            for _ in range(5):
                screen.fill(BACKGROUND)
                draw_walls()
                draw_markers()
                draw_info()
                for pr, pc in solved_path:
                    draw_cell(pr, pc, YELLOW)
                pygame.display.flip()
                pygame.time.wait(100)
                screen.fill(BACKGROUND)
                draw_walls()
                draw_markers()
                draw_info()
                for pr, pc in solved_path:
                    draw_cell(pr, pc, DARK_RED)
                pygame.display.flip()
                pygame.time.wait(100)
            return True
        
        moves = []
        if r > 0 and north_wall[r][c] == 0 and not solver_visited[r-1][c]:
            moves.append((r-1, c))
        if r < ROWS-1 and north_wall[r+1][c] == 0 and not solver_visited[r+1][c]:
            moves.append((r+1, c))
        if c > 0 and east_wall[r][c-1] == 0 and not solver_visited[r][c-1]:
            moves.append((r, c-1))
        if c < COLS-1 and east_wall[r][c] == 0 and not solver_visited[r][c+1]:
            moves.append((r, c+1))
        
        if moves:
            nr, nc = moves[0]
            solver_visited[nr][nc] = True
            stack.append((nr, nc))
        else:
            dead_r, dead_c = stack.pop()
            dead_ends.append((dead_r, dead_c))
    
    return False

def main():
    generate_maze()
    
    solved = False
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_SPACE and not solved:
                    solved = solve_maze()
                if event.key == pygame.K_r:
                    generate_maze()
                    solved = False
        
        if solved and solved_path:
            screen.fill(BACKGROUND)
            draw_walls()
            draw_markers()
            draw_info()
            for pr, pc in solved_path:
                draw_cell(pr, pc, DARK_RED)
            pygame.display.flip()
        else:
            screen.fill(BACKGROUND)
            draw_walls()
            draw_markers()
            draw_info()
            pygame.display.flip()
        
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
