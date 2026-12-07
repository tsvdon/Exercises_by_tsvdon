from collections import deque

# input
rows, cols = map(int, input().split())
matrix = [[" " for _ in range(cols)] for _ in range(rows)]
string = deque(input())

# logic and output
string_copy = string.copy()

for r in range(rows):
    if r % 2 == 0:
        for c in range(cols):
            if len(string_copy) == 0:
                string_copy = string.copy()
            matrix[r][c] = string_copy.popleft()
    else:
        for c in range(cols - 1, -1, -1):
            if len(string_copy) == 0:
                string_copy = string.copy()
            matrix[r][c] = string_copy.popleft()
    print(*matrix[r], sep="")