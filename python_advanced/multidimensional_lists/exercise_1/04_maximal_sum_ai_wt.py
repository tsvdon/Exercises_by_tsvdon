# worthy_task :)

import time
start_time = time.time()

rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

max_sum = float('-inf')
best_row = 0
best_col = 0

for r in range(rows - 2):
    for c in range(cols - 2):
        current_sum = sum(
            matrix[r + i][c + j]
            for i in range(3)
            for j in range(3)
        )
        if current_sum > max_sum:
            max_sum = current_sum
            best_row = r
            best_col = c

print(f"Sum = {max_sum}")
for r in range(best_row, best_row + 3):
    print(*matrix[r][best_col:best_col + 3])

end_time = time.time()
print(end_time - start_time)