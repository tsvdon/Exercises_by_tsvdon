# worthy_task :)

# AI gave improvements to this, not implemented

MOVES = {
    "L": (0, -1),
    "R": (0, 1),
    "U": (-1, 0),
    "D": (1, 0),
}

# input
rows, cols = map(int, input().split())
grid = [list(input()) for _ in range(rows)]
commands = list(input())

# logic
cpr, cpc = 0, 0
bunnies = set()
escape = False
end = False

for i in range(rows):
    for j in range(cols):
        cell = grid[i][j]
        if cell == 'P':
            cpr, cpc = i, j
            grid[i][j] = '.'
        elif cell == 'B':
            bunnies.add((i, j))

for command in commands:
    npr = cpr + MOVES[command][0]
    npc = cpc + MOVES[command][1]
    if 0 <= npr < rows and 0 <= npc < cols:
        if grid[npr][npc] == 'B':
            end = True
        cpr, cpc = npr, npc
    else:
        escape = True

    new_bunnies = set()
    for bunny in bunnies:
        cbr, cbc = bunny[0], bunny[1]
        for r, c in MOVES.values():
            nbr = cbr + r
            nbc = cbc + c
            if 0 <= nbr < rows and 0 <= nbc < cols:
                new_bunnies.add((nbr, nbc))
                grid[nbr][nbc] = 'B'
    bunnies |= new_bunnies

    if (npr, npc) in bunnies:
        end = True

    if escape or end:
        for row in grid:
            print(''.join(row))
        print(f"{'won:' if escape else 'dead:'} {cpr} {cpc}")
        break