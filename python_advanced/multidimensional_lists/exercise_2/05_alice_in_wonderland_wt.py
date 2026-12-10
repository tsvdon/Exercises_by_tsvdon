# worthy_task :)

# solved at the first attempt, but simplified logic with AI then

# constants
COMMANDS = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

# input, logic and output
def main() -> None:
    size = int(input())
    grid = []
    current_row = current_col = -1
    collected_tea = 0
    result = False

    for row_index in range(size):
        row = input().split()
        for col_index, cell in enumerate(row):
            if cell == 'A':
                current_row = row_index
                current_col = col_index
                row[col_index] = '*'
        grid.append(row)

    while True:
        command = input()
        if command == "":
            break
        row_move, col_move = COMMANDS[command]
        current_row, current_col = current_row + row_move, current_col + col_move

        if not (0 <= current_row < size and 0 <= current_col < size):
            break

        cell = grid[current_row][current_col]
        grid[current_row][current_col] = "*"

        if cell == 'R':
            break
        elif cell.isdecimal():
            collected_tea += int(cell)
            if collected_tea >= 10:
                result = True
                break

    if result:
        print("She did it! She went to the party.")
    else:
        print("Alice didn't make it to the tea party.")
    for row in grid:
        print(*row)

# run
main()