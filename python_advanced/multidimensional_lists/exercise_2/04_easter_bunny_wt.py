# worthy_task

# again improved with AI

# constants
MOVES = {
    "up": (-1, 0),
    "right": (0, 1),
    "down": (1, 0),
    "left": (0, -1)
}


# helper functions
def find_bunny(grid: list[list[str]]) -> tuple[int, int] | None:
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell == "B":
                return row_index, col_index


def traverse(r: int, c: int, grid: list[list[str]]) -> tuple[int | None, str, list[list[int]]]:
    size = len(grid)
    best_score = None
    best_direction = ""
    best_cells = []

    for direction, (dr, dc) in MOVES.items():
        current_score = 0
        current_cells = []
        nr, nc = r + dr, c + dc

        while 0 <= nr < size and 0 <= nc < size and grid[nr][nc] != "X":
            current_score += int(grid[nr][nc])
            current_cells.append([nr, nc])
            nr, nc = nr + dr, nc + dc

        if not current_cells:
            continue

        if best_score is None or current_score > best_score:
            best_score = current_score
            best_direction = direction
            best_cells = current_cells

    return best_score, best_direction, best_cells


# input and output
def main() -> None:
    size = int(input())
    grid = [input().split() for _ in range(size)]

    bunny_row, bunny_col = find_bunny(grid)
    best_score, best_direction, best_cells = traverse(bunny_row, bunny_col, grid)

    print(best_direction)
    print(*best_cells, sep="\n")
    print(best_score)


# execute
main()