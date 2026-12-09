# input
size = int(input())
grid = [[int(x) for x in input().split()] for _ in range(size)]

# logic and output
while True:
    command = input()
    if command == "END":
        for row in grid:
            print(*row)
        break
    action, r, c, val = command.split()
    r, c, val = int(r), int(c), int(val)
    if not (0 <= r < size and 0 <= c < size):
        print("Invalid coordinates")
        continue
    if action == "Add":
        grid[r][c] += val
    elif action == "Subtract":
        grid[r][c] -= val