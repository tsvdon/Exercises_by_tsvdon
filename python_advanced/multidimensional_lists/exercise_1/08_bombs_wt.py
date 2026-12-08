# worthy_task :)

# functions
def detonate_surrounding_cells(bomb_coordinates: tuple) -> None:
    row, col = bomb_coordinates
    bomb_value = matrix[row][col]

    if bomb_value > 0:
        matrix[row][col] = 0
        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if r == row and c == col:
                    continue
                if 0 <= r < n and 0 <= c < n:
                    cell_value = matrix[r][c]
                    if cell_value > 0:
                        matrix[r][c] -= bomb_value
    # for i in range(n):
    #     print(*matrix[i])

# input
n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
bombs = [tuple(map(int, pair.split(","))) for pair in input().split()]

# logic
for bomb in bombs:
    detonate_surrounding_cells(bomb)

live_cells = [matrix[i][j] for i in range(n) for j in range(n) if matrix[i][j] > 0]

# output
print(f"Alive cells: {len(live_cells)}")
print(f"Sum: {sum(live_cells)}")
for i in range(n):
    print(*matrix[i])