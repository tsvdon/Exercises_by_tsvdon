# worthy_task :)

# this is just an improvement of my task; there is even, supposedly, a better solution,
# not at all based on my solution

def is_valid(r: int, c: int, size: int) -> bool:
    return 0 <= r < size and 0 <= c < size


def detonate_bomb(grid: list[list[int]], bomb_coords: tuple[int, int]) -> None:
    row, col = bomb_coords
    size = len(grid)

    if not is_valid(row, col, size) or grid[row][col] <= 0:
        return

    damage = grid[row][col]
    grid[row][col] = 0

    for r in range(row - 1, row + 2):
        for c in range(col - 1, col + 2):
            if is_valid(r, c, size) and grid[r][c] > 0:
                grid[r][c] -= damage


n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
bombs = [tuple(map(int, pair.split(","))) for pair in input().split()]

for bomb in bombs:
    detonate_bomb(matrix, bomb)

alive_cells = [cell for row in matrix for cell in row if cell > 0]

print(f"Alive cells: {len(alive_cells)}")
print(f"Sum: {sum(alive_cells)}")
for row in matrix:
    print(*row)