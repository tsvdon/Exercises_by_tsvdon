# worthy_task :)

# My initial code for this task passed Judge without an error,
# but I improved the code with AI afterwards.

# There is even a more Pythonic solution per AI,
# but using stuff I have not studied yet.

# functions
def make_next_move(
        current_position_: tuple[int, int],
        command_: str,
        size_: int
) -> tuple[int, int]:
    next_row_ = current_position_[0] + MOVES[command_][0]
    next_col_ = current_position_[1] + MOVES[command_][1]
    if 0 <= next_row_ < size_ and 0 <= next_col_ < size_:
        return next_row_, next_col_
    return current_position_[0], current_position_[1]

MOVES = {
    "left": (0, -1),
    "right": (0, 1),
    "up": (-1, 0),
    "down": (1, 0),
}

# input
size = int(input())
commands = input().split()
grid = [input().split() for _ in range(size)]

# logic
current_position = (0, 0)
remaining_coal = 0

for r in range(size):
    for c in range(size):
        cell = grid[r][c]
        if cell == "s":
            current_position = (r, c)
        elif cell == "c":
            remaining_coal += 1

for command in commands:
    current_position = make_next_move(current_position, command, size)
    r, c = current_position
    current_value = grid[r][c]
    if current_value == "c":
        remaining_coal -= 1
        grid[r][c] = "*"
        if not remaining_coal:
            print(f"You collected all coal! ({r}, {c})")
            break
    elif current_value == "e":
        print(f"Game over! ({r}, {c})")
        break
else:
    print(f"{remaining_coal} pieces of coal left. ({current_position[0]}, {current_position[1]})")