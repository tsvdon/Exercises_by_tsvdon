# worthy_task

# 1 test case corrected and overall improved with AI

# constants
GRID_SIZE = 5
DIRECTIONS = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}


def is_within_grid(row: int, col: int) -> bool:
    return 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE


def move(current_row: int, current_col: int, direction: str, steps: int, grid: list[list[str]]) -> tuple[int, int]:
    d_row, d_col = DIRECTIONS[direction]
    new_row, new_col = current_row + d_row * steps, current_col  + d_col * steps
    if is_within_grid(new_row, new_col) and grid[new_row][new_col] == ".":
        return new_row, new_col
    return current_row, current_col


def shoot(current_row: int, current_col: int, direction: str, grid: list[list[str]]) -> list[int]:
    shot_target = []
    d_row, d_col = DIRECTIONS[direction]
    new_row, new_col = current_row + d_row, current_col + d_col
    while is_within_grid(new_row, new_col):
        if grid[new_row][new_col] == "x":
            shot_target += [new_row, new_col]
            grid[new_row][new_col] = "."
            return shot_target
        new_row, new_col = new_row + d_row, new_col + d_col
    return shot_target


def main() -> None:
    current_row = current_col = -1
    remaining_targets = 0
    grid = []
    shot_targets = []

    for row_index in range(GRID_SIZE):
        row = input().split()
        for col_index, cell in enumerate(row):
            if cell == "A":
                current_row = row_index
                current_col = col_index
                row[col_index] = "."
            elif cell == "x":
                remaining_targets += 1
        grid.append(row)

    commands_count = int(input())

    for _ in range(commands_count):
        command = input()
        if command.startswith("move"):
            direction, steps = command.split()[1:]
            steps = int(steps)
            current_row, current_col = move(current_row, current_col, direction, steps, grid)
        elif command.startswith("shoot"):
            direction = command.split()[1]
            shot_target = shoot(current_row, current_col, direction, grid)
            if shot_target:
                shot_targets.append(shot_target)
                remaining_targets -= 1
                if remaining_targets == 0:
                    print(f"Training completed! All {len(shot_targets)} targets hit.")
                    break
    else:
        print(f"Training not completed! {remaining_targets} targets left.")

    if shot_targets:
        print(*shot_targets, sep="\n")


main()