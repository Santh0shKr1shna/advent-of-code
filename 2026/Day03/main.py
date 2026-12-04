import os
from functools import cache

def part_one(grid):
    squares = 0

    rows = len(grid)
    cols = len(grid[0])

    for i in range(rows-1):
        for j in range(cols-1):
            if grid[i][j] == '#':
                for runner in range(j+1, cols):
                    if grid[i][runner] == '#':
                        length = runner - j

                        if i + length < rows and grid[i+length][j] == '#' and grid[i+length][j+length] == '#':
                            squares += 1


    return squares

def part_two(grid):
    squares = 0

    rows = len(grid)
    cols = len(grid[0])

    for i in range(rows-1):
        for j in range(cols-1):
            if grid[i][j] == '#':
                for dx in range(1, min(cols-j, rows-i)):
                    for dy in range(0, min(j+1, rows-i-dx)):
                        if grid[i+dy][j+dx] == '#' and grid[i+dy+dx][j+dx-dy] == '#' and grid[i+dx][j-dy] == '#':
                            squares += 1


    return squares


if __name__ == "__main__":
    # Init
    grid = []

    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
        for line in file:
            line = line.strip()
            grid.append(list(line))


    print(part_one(grid))
    print(part_two(grid))