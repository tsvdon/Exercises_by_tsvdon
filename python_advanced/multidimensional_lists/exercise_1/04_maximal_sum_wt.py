# worthy_task :)

import time
start_time = time.time()

# input
rows, cols = map(int, input().split())

# logic
max_sum = None
matrix = []
last_coordinate = ()
last_matrix = []

for i in range(rows):
    matrix.append(list(map(int, input().split())))
    for j in range(cols):
        if i >= 2 and j >= 2:
            current_sum = 0
            for k in range(i - 2, i + 1):
                for l in range(j - 2, j + 1):
                    current_sum += matrix[k][l]
            if max_sum is None or current_sum > max_sum:
                max_sum = current_sum
                last_coordinate = (i, j)

# next avoided in other solutions
last_row, last_col = last_coordinate
for i in range(last_row - 2, last_row + 1):
    last_matrix.append([])
    for j in range(last_col - 2, last_col + 1):
        last_matrix[-1].append(matrix[i][j])

# output
print(f"Sum = {max_sum}")
for i in range(3):
    print(*last_matrix[i])

end_time = time.time()
print(end_time - start_time)