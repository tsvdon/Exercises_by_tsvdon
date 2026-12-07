# worthy_task :)

import time
start_time = time.time()

# input
rows, cols = map(int, input().split())

# logic
max_sum = None
matrix = []
last_coordinate = ()

for i in range(rows):
    matrix.append(list(map(int, input().split())))
    for j in range(cols):
        if i >= 2 and j >= 2:
            current_sum = sum (
                matrix[i - k][j - l]
                for k in range(3)
                for l in range(3)
            )
            if max_sum is None or current_sum > max_sum:
                max_sum = current_sum
                last_coordinate = (i, j)

last_row, last_col = last_coordinate

# output
print(f"Sum = {max_sum}")
for i in range(last_row - 2, last_row + 1):
    print(*matrix[i][last_col - 2:last_col + 1])

end_time = time.time()
print(end_time - start_time)