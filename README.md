# A* Pathfinding Algorithm

## Project Overview

This project implements the A* (A-Star) search algorithm using Python to find the shortest path between two positions in a two-dimensional grid while avoiding obstacles.

The algorithm is commonly used in pathfinding applications, robotics, navigation systems, and game development.

## Features

- Finds the shortest possible path between a starting point and a destination.
- Avoids obstacles and blocked positions.
- Uses Manhattan distance as a heuristic.
- Uses a priority queue for efficient path exploration.
- Reconstructs the final path from the destination to the starting point.
- Validates grid dimensions and starting and ending positions.
- Handles situations where no valid path exists.

## Technologies Used

- Python 3.10+
- heapq
- itertools
- typing

No external libraries are required.

## How It Works

The algorithm uses the A* evaluation formula:

**f(n) = g(n) + h(n)**

Where:

- **g(n):** The actual cost of travelling from the starting position to the current position.
- **h(n):** The estimated cost from the current position to the destination.
- **f(n):** The estimated total cost of the path.

This implementation uses Manhattan distance as its heuristic and allows movement in four directions: up, down, left, and right.

## Grid Representation

The environment is represented as a two-dimensional grid:

- `0` represents a walkable position.
- `1` represents an obstacle.

The algorithm searches for a valid route without passing through obstacles.

## Project Structure

```text
python-algorithm-projects/
│
├── astar_pathfinding.py
└── README.md
```

## How to Run

1. Ensure Python 3.10 or later is installed.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python astar_pathfinding.py
```

The program will execute the example pathfinding problem and display the shortest path and the total number of steps.

## Main Functions

| Function | Description |
|---|---|
| `heuristic()` | Calculates Manhattan distance between two positions. |
| `get_neighbors()` | Identifies valid neighboring positions. |
| `reconstruct_path()` | Reconstructs the final route. |
| `astar()` | Implements the A* search algorithm. |
| `main()` | Executes the example problem. |

## Limitations

- Movement is restricted to four directions.
- Diagonal movement is not supported.
- Each movement has an equal cost of one.

## Purpose

This project demonstrates the implementation of a search algorithm, problem-solving techniques, modular programming, and the use of Python data structures such as dictionaries, lists, and priority queues.
