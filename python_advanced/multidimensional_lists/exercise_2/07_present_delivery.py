MOVES = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}


def move(command: str, santa_row: int, santa_col: int, grid: list[list[str]], presents_count: int, nice_kids_presents_count: int) -> tuple[int, int, int, int]:
    move_row, move_col = MOVES[command]
    new_row, new_col = santa_row + move_row, santa_col + move_col

    if not (0 <= santa_row < len(grid) and 0 <= santa_col < len(grid)):
        return new_row, new_col, presents_count, nice_kids_presents_count

    santa_row, santa_col = new_row, new_col
    cell = grid[santa_row][santa_col]
    grid[santa_row][santa_col] = "-"

    if cell == "V":
        presents_count -= 1
        nice_kids_presents_count += 1
    elif cell == "C":
        for direction_row, direction_col in MOVES.values():
            new_row, new_col = santa_row + direction_row, santa_col + direction_col
            if grid[new_row][new_col] in ("X", "V") and presents_count > 0:
                if grid[new_row][new_col] == "V":
                    nice_kids_presents_count += 1
                presents_count -= 1
                grid[new_row][new_col] = "-"

    return santa_row, santa_col, presents_count, nice_kids_presents_count


def print_grid(grid: list[list[str]]) -> None:
    for row in grid:
        print(*row)


def main() -> None:
    presents_count = int(input())
    grid_size = int(input())
    grid = []
    santa_row, santa_col = -1, -1
    nice_kids_count = 0
    nice_kids_presents_count = 0

    for row_index in range(grid_size):
        row = input().split()
        if "S" in row:
            santa_row, santa_col = row_index, row.index("S")
            row[santa_col] = "-"
        nice_kids_count += row.count("V")
        grid.append(row)

    while presents_count > 0:
        command = input()
        if command == "Christmas morning":
            break
        santa_row, santa_col, presents_count, nice_kids_presents_count = move(
            command, santa_row, santa_col, grid, presents_count, nice_kids_presents_count
        )

    grid[santa_row][santa_col] = "S"

    if presents_count == 0 and nice_kids_presents_count < nice_kids_count:
            print("Santa ran out of presents!")

    print_grid(grid)

    if nice_kids_presents_count == nice_kids_count:
        print(f"Good job, Santa! {nice_kids_count} happy nice kid/s.")
    elif nice_kids_presents_count < nice_kids_count:
        print(f"No presents for {nice_kids_count - nice_kids_presents_count} nice kid/s.")

main()