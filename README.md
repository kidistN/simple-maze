# Maze Generator & Solver

An interactive maze generation and solving program built with Pygame. Watch as a "mouse" eats through walls to create a perfect maze, then watch as backtracking finds the solution path!

## Features

- **Interactive Maze Generation**: Watch the red mouse eat through walls using DFS algorithm
- **Real-time Animation**: See the maze being built step by step
- **Maze Solving**: Backtracking algorithm finds path from left edge (S) to right edge (E)
- **Visual Feedback**:
  - 🔴 Red mouse - Current position
  - 🟥 Dark red cells - Current solution path
  - 🔵 Blue cells - Dead ends (backtracked)
  - 🟢 Green S - Start position
  - 🟡 Yellow E - End position
- **Bonus Feature**: Random cycles (1 in 20 chance) create loops that break the "left-hand rule"

## Controls

| Key | Action |
|-----|--------|
| `SPACE` | Solve the current maze |
| `R` | Generate a brand new maze |
| `ESC` | Exit the program |

## Installation

### Prerequisites
- Python 3.7 or higher
- Pygame

### Install Pygame(on bash)
pip install pygame

video record : https://www.loom.com/share/d7e8708fd0a844a59e417867aefcad6d

