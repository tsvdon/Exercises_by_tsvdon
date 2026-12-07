from collections import deque

# input
rows, cols = map(int, input().split())
string = deque(input())

# logic and output
string_copy = string.copy()
matrix = []

for r in range(rows):
    matrix.append(deque())
    if r % 2 == 0:
        for c in range(cols):
            if len(string_copy) == 0:
                string_copy = string.copy()
            matrix[r].append(string_copy.popleft())
    else:
        for c in range(cols):
            if len(string_copy) == 0:
                string_copy = string.copy()
            matrix[r].appendleft(string_copy.popleft())
    print(*matrix[r], sep="")