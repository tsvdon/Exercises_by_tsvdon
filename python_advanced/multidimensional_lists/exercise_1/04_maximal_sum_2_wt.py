# worthy_task :)

import time
start_time = time.time()

# input
rows, cols = map(int, input().split())
matrix = [[int(x) for x in input().split()] for _ in range(rows)]

# logic
max_sum = None
first_coordinate = ()

for row in range(rows - 2):
    for col in range(cols - 2):
        current_sum = 0
        for i in range(row, row + 3):
            for j in range(col, col + 3):
                current_sum += matrix[i][j]
        if max_sum is None or current_sum > max_sum:
            max_sum = current_sum
            first_coordinate = (row, col)

first_row, first_col = first_coordinate

# output
print(f"Sum = {max_sum}")
for i in range(first_row, first_row + 3):
    print(*matrix[i][first_col:first_col + 3])

end_time = time.time()
print(end_time - start_time)