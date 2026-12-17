
"""A* pathfinding algorithm for a two-dimensional grid."""

from heapq import heappop, heappush
from itertools import count
from typing import Optional

Position = tuple[int, int]


def heuristic(a: Position, b: Position) -> int:
    """Calculate Manhattan distance between two positions."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(
    position: Position,
    grid: list[list[int]],
) -> list[Position]:
    """Return valid neighboring positions that are not blocked."""
    rows, cols = len(grid), len(grid[0])
    row, col = position

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    ]

    neighbors = []

    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc

        if (
            0 <= new_row < rows
            and 0 <= new_col < cols
            and grid[new_row][new_col] == 0
        ):
            neighbors.append((new_row, new_col))

    return neighbors


def reconstruct_path(
    came_from: dict[Position, Position],
    current: Position,
) -> list[Position]:
    """Reconstruct the shortest path from the goal to the start."""
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    return path[::-1]


def astar(
    grid: list[list[int]],
    start: Position,
    goal: Position,
) -> Optional[list[Position]]:
    """
    Find the shortest path through a grid using A*.

    Grid values:
        0 = walkable cell
        1 = obstacle

    Returns a list of positions or None if no path exists.
    """
    if not grid or not grid[0]:
        raise ValueError("Grid cannot be empty.")

    if any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("Grid must be rectangular.")

    rows, cols = len(grid), len(grid[0])

    for position in (start, goal):
        row, col = position
        if not (0 <= row < rows and 0 <= col < cols):
            raise ValueError(f"Position {position} is outside the grid.")

        if grid[row][col] == 1:
            raise ValueError(f"Position {position} is blocked.")

    if start == goal:
        return [start]

    tie_breaker = count()
    priority_queue = [
        (heuristic(start, goal), next(tie_breaker), start)
    ]

    came_from: dict[Position, Position] = {}
    g_score = {start: 0}

    while priority_queue:
        _, _, current = heappop(priority_queue)

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current, grid):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                heappush(
                    priority_queue,
                    (f_score, next(tie_breaker), neighbor),
                )

    return None


def main() -> None:
    """Run an example pathfinding problem."""
    grid = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
    ]

    start = (0, 0)
    goal = (4, 4)

    path = astar(grid, start, goal)

    if path:
        print("Shortest path found:")
        print(path)
        print(f"Number of steps: {len(path) - 1}")
    else:
        print("No valid path exists.")


if __name__ == "__main__":
    main()
