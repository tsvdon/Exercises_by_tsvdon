# worthy_task :)

# this was improved per AI, but not for speed

# constants
KNIGHT_MOVES = (
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2), (1, 2),
    (2, -1), (2, 1)
)


# helper functions
def count_attacks(
        r: int,
        c: int,
        grid: list[list[str]]
) -> int:
    size = len(grid)
    attacks = 0

    for dr, dc in KNIGHT_MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < size and 0 <= nc < size:
            if grid[nr][nc] == "K":
                attacks += 1

    return attacks


# input
def main() -> None:
    size = int(input())
    grid = [list(input()) for _ in range(size)]
    solve(grid)


# logic and output
def solve(grid: list[list[str]]) -> None:
    size = len(grid)
    removed_knights = 0

    while True:
        max_attacks = 0
        knight_to_remove = None

        for r in range(size):
            for c in range(size):
                cell = grid[r][c]
                if cell == "K":
                    attacks = count_attacks(r, c, grid)
                    if attacks > max_attacks:
                        max_attacks = attacks
                        knight_to_remove = (r, c)

        if not knight_to_remove:
            print(removed_knights)
            break

        kr, kc = knight_to_remove
        grid[kr][kc] = "0"
        removed_knights += 1


# execute
main()